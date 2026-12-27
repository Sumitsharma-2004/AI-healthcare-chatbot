import unittest
from unittest.mock import Mock
from urllib.parse import parse_qs, urlparse

from streamlit.testing.v1 import AppTest

from medibot import find_terms, maps_url, reply


class ChatTests(unittest.TestCase):
    def test_distinct_long_phrases_in_order(self):
        self.assertEqual(find_terms("COLD hands, dry  cough & dry cough; neck pain."),
                         ["cold hands", "dry cough", "neck pain"])
        self.assertEqual(find_terms("Vegas, painting and coffee"), [])

    def test_unmatched_input_never_reaches_model(self):
        mock = Mock()
        for text in ("", "  ", "weather forecast"):
            self.assertFalse(reply(text, True, mock)[1])
        mock.assert_not_called()

    def test_model_receives_original_context(self):
        mock = Mock(return_value="A fictional summary.")
        example = "No fever. The dry cough started yesterday."
        self.assertIn("fictional summary", reply(example, True, mock)[0])
        self.assertEqual(mock.call_args.args[0][1], ("human", example))

    def test_missing_model_keeps_the_chat_usable(self):
        for mock in (Mock(side_effect=ConnectionError("internal details")), Mock(return_value="")):
            text, ready = reply("cough", True, mock)
            self.assertTrue(ready)
            self.assertIn("unavailable", text)
            self.assertNotIn("internal details", text)

    def test_search_parameters(self):
        url = urlparse(maps_url("Dentist", "A & B #1"))
        self.assertEqual(url.netloc, "www.google.com")
        self.assertEqual(parse_qs(url.query), {"api": ["1"], "query": ["Dentist A & B #1"]})
        self.assertIn("near+me", maps_url("Healthcare centre"))
        with self.assertRaises(ValueError):
            maps_url("unknown")


class InterfaceTests(unittest.TestCase):
    def test_sample_all_follow_ups_and_reset(self):
        app = AppTest.from_file("app.py").run()
        next(b for b in app.button if b.label.startswith("Try")).click().run()
        self.assertEqual(len(app.chat_message), 2)
        self.assertIn("When did", app.info[0].value)
        app.radio[0].set_value("Healthcare centres").run()
        self.assertIn("Healthcare+centre", app.get("link_button")[0].proto.url)
        app.radio[0].set_value("Specialists").run()
        app.selectbox[0].select("Dentist").run()
        app.text_input[0].set_value("Gwalior").run()
        link = app.get("link_button")[0].proto.url
        self.assertIn("Dentist+Gwalior", link)
        self.assertNotIn("cough", link)
        app.sidebar.button[0].click().run()
        self.assertEqual(len(app.chat_message), 0)
        self.assertFalse(app.radio)
        self.assertFalse(app.exception)

    def test_alternate_views(self):
        for page in ("app2.py", "app3.py"):
            app = AppTest.from_file(page).run()
            app.chat_input[0].set_value("unknown word").run()
            self.assertFalse(app.radio)
            app.chat_input[0].set_value("No fever, just a dry cough.").run()
            self.assertEqual(len(app.chat_message), 4)
            self.assertEqual(bool(app.selectbox), page == "app3.py")
            self.assertFalse(app.exception)


if __name__ == "__main__":
    unittest.main()
