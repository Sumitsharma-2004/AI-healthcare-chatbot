"""Run locally with python -m streamlit run app.py."""
import streamlit as st

from medibot import SPECIALTIES, maps_url, reply

EXAMPLE = "A fictional visitor mentions a dry cough for two days but no fever."


def follow_up(specialists_first):
    choices = ("Questions to consider", "Healthcare centres", "Specialists")
    choice = st.radio("Explore this example", choices, index=2 if specialists_first else 0,
                      horizontal=True, key="action")
    if choice == choices[0]:
        st.info("When did the fictional symptoms start? What changed over time? "
                "Which terms in the example were explicitly ruled out?")
        return

    category = "Healthcare centre"
    if choice == choices[2]:
        category = st.selectbox("Choose a category", SPECIALTIES, key="category")
    city = st.text_input("City (optional)", max_chars=60, placeholder="Gwalior", key="city")
    st.caption("Opening Google Maps shares the selected category and city with Google. "
               "A blank city uses ‘near me’. No chat text is included in the link.")
    st.link_button("Search Google Maps ↗", maps_url(category, city))


def clear():
    for key in ("messages", "ready", "action", "category", "city"):
        st.session_state.pop(key, None)


def run(view="full"):
    st.set_page_config(page_title="MediBot · Language demo", page_icon="💬")
    st.title("MediBot")
    st.write("Explore how a chatbot reads a fictional symptom description.")
    st.warning("Use made-up examples only. This demo cannot diagnose, recommend treatment "
               "or handle emergencies. Model output can be wrong.")
    with st.sidebar:
        st.subheader("Response mode")
        enabled = st.toggle("Use local Ollama", value=False)
        st.caption("Sends the example to llama3.2:1b on the Streamlit host."
                   if enabled else "Phrase matching works without a model.")
        st.button("Clear chat", on_click=clear)

    messages = st.session_state.setdefault("messages", [])
    example = st.button("Try a sample description") if not messages else False
    text = st.chat_input("Write a fictional example", max_chars=500)
    if example:
        text = EXAMPLE
    if text and text.strip():
        with st.spinner("Reading the example…"):
            answer, ready = reply(text.strip(), use_model=enabled)
        messages.extend([("user", text.strip()), ("assistant", answer)])
        st.session_state.ready = ready
        st.session_state.pop("action", None)
        st.rerun()

    for role, body in messages:
        with st.chat_message(role):
            st.text(body)
    if view != "simple" and st.session_state.get("ready"):
        follow_up(view == "specialist")


if __name__ == "__main__":
    run()
