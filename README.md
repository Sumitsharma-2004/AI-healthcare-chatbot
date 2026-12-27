# MediBot

MediBot is a Streamlit prototype for exploring how a local language model handles symptom descriptions. I worked on the Python backend as part of a two-person team.

**For demonstration only.** Use fictional examples. The model can produce incorrect information. This project is unsuitable for diagnosis, treatment or emergency decisions.

## How a message moves through the app

1. **Input** — Streamlit collects a description in a chat interface.
2. **Matching** — Python checks the input against symptom keywords and synonyms. The matching code uses `difflib` to handle some spelling variations.
3. **Generation** — LangChain's `ChatOllama` sends a prompt to `llama3.2:1b` running on the local Ollama server.
4. **Display** — Streamlit displays the response and keeps the chat history in session state.

## Which file should I open?

| File | Purpose |
| --- | --- |
| [app.py](app.py) | Main chat interface with follow-up options |
| [app2.py](app2.py) | Simpler version of the symptom input and response flow |
| [app3.py](app3.py) | Variant that maps generated text to specialist categories |

Start with [app.py](app.py) to review the input checks, prompt handling and chat interface together.

## Run locally

Install Python and [Ollama](https://ollama.com/). From the project folder, create a virtual environment.

```bash
python -m venv .venv
```

Activate it with `.\.venv\Scripts\Activate.ps1` in Windows PowerShell or `source .venv/bin/activate` on macOS or Linux.

If Ollama is not already running, start it with `ollama serve` in a separate terminal. Then run these commands in the activated environment.

```bash
python -m pip install -r requirements.txt
ollama pull llama3.2:1b
python -m streamlit run app.py
```

Open the local URL printed by Streamlit. To try another variant, replace `app.py` with `app2.py` or `app3.py`.

## Limitations

- Keyword matching checks vocabulary. It cannot determine whether a description is medically meaningful.
- The app expects Ollama at `http://localhost:11434`. If the model is missing, check `ollama list` for the exact tag above.
- The public code does not query a live map or verified provider directory. Treat any generated names or locations as unverified.

## Contributors

Sumit Sharma and Priya Rajput · Academic demonstration project.
