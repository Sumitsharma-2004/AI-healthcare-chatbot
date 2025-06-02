 MediBot (AI healthcare chatbot)

A Streamlit-based intelligent healthcare assistant that helps users analyze symptoms and provides potential diagnoses, precautionary advice, and recommendations for nearby healthcare centers or specialist doctors.

  Key Features

- Accepts user input of symptoms via chat interface.
- Uses fuzzy matching and synonym expansion for better symptom detection.
- Interfaces with the `llama3.2:1b` model through Langchain and Ollama for natural language understanding.
- Displays custom responses and suggestions based on symptoms.
- Includes options for:
  - General advice
  - Nearby healthcare centers
  - Specialist doctor recommendations

  How to Run

1. Install dependencies  
   Use the provided `requirements.txt` file:

   ```bash
   pip install -r requirements.txt
   ```

2. Run the app  
   Run any of the Streamlit apps, e.g.,

   ```bash
   streamlit run app.py
   ```

3. Start Ollama server (if not already running):  
   Make sure Ollama is installed and running locally at `http://localhost:11434`.

   For example, using Ollama CLI:

   ```bash
   ollama serve
   ```

  Files Overview

- `app.py` – Full-featured chatbot with symptom validation, LLM responses, and interactive follow-up options.
- `app2.py` – Streamlined version for symptom analysis without extra options.
- `app3.py` – Includes additional specialist recommendation logic based on LLM analysis.

  Technologies Used

- Python
- Streamlit
- Langchain
- Ollama
- LLAMA 3 model
- difflib (for fuzzy matching)

  Contributors

-Sumit Sharma
-Priya Rajput

  License

This project is for educational and demonstration purposes.
