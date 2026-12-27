# MediBot

MediBot is a Streamlit chatbot for exploring how software reads fictional symptom descriptions. It can run entirely in phrase-matching mode or pass the original example to a local language model through LangChain.

**Academic demo only.** Use made-up examples. The app cannot diagnose, recommend treatment or handle emergencies. Generated text may be wrong.

![MediBot running a fictional example in phrase-matching mode](demo.png)

## Try it in a minute

Use Python 3.12. From the project folder, create a virtual environment with `python -m venv .venv`. Activate it with `.\.venv\Scripts\Activate.ps1` on Windows PowerShell or `source .venv/bin/activate` on macOS or Linux.

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Choose **Try a sample description**. The example mentions a dry cough but explicitly denies fever. Both terms appear in the text, so the matcher lists both. This is a useful way to see why keyword detection alone cannot establish which symptoms are present.

- **Questions to consider** prompts the reader to check timing and negation.
- **Healthcare centres** and **Specialists** let the reader build a [Google Maps search](https://developers.google.com/maps/documentation/urls/get-started). Opening the link sends the selected category and optional city to Google. The app leaves chat text out of the URL and does not retrieve or verify providers.
- **Clear chat** starts a fresh transcript. Messages live in Streamlit session state. The app does not write a conversation database.

## Optional local model

Install [Ollama](https://ollama.com/), run `ollama pull llama3.2:1b` and start `ollama serve` if the service is stopped. Enable **Use local Ollama** in the sidebar before entering an example. The server must be reachable at `http://127.0.0.1:11434` on the machine running Streamlit.

The model receives the full current message, including timing and negative statements. It is prompted to summarise and ask a question. Earlier turns are displayed for the reader and excluded from the prompt. A failed request keeps the phrase matches and follow-up controls available.

## Code and tests

| File | What it covers |
| --- | --- |
| [medibot.py](medibot.py) | Multi-word matching, local model adapter and encoded search links |
| [app.py](app.py) | Main chat, session state and follow-up controls |
| [app2.py](app2.py) and [app3.py](app3.py) | Compact and specialist-first views using the shared app |
| [test_medibot.py](test_medibot.py) | Unit tests and Streamlit interactions, including reset and model failure |

Run `python -m unittest -v`. Tests use simulated model responses and inspect link destinations without contacting Google or downloading model weights.

## Contributors

Sumit Sharma and Priya Rajput · Two-person academic project. My focus was the Python backend, prompts and model integration.
