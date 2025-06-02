import streamlit as st
from langchain_ollama import ChatOllama
from difflib import get_close_matches

# List of healthcare-related keywords (symptoms dataset)
valid_keywords = [
    "fever", "cold", "cough", "sore throat", "headache", "runny nose",
    "stuffy nose", "sneezing", "chills", "fatigue", "weakness", "dizziness",
    "nausea", "vomiting", "diarrhea", "constipation", "abdominal pain",
    "stomach ache", "heartburn", "bloating", "gas", "cramps", "chest pain",
    "shortness of breath", "wheezing", "tight chest", "palpitations",
    "irregular heartbeat", "back pain", "neck pain", "shoulder pain",
    "joint pain", "muscle pain", "leg pain", "arm pain", "swelling",
    "redness", "rash", "itching", "burning sensation", "bruising",
    "dry skin", "scaly skin", "sensitivity to light", "blurred vision",
    "double vision", "eye pain", "dry eyes", "watery eyes", "ringing in ears",
    "hearing loss", "ear pain", "sore tongue", "loss of taste", "loss of smell",
    "bleeding gums", "toothache", "bad breath", "dry mouth", "difficulty swallowing",
    "hoarseness", "frequent urination", "painful urination", "blood in urine",
    "yellow skin", "yellow eyes", "weight loss", "weight gain", "loss of appetite",
    "swollen glands", "hair loss", "sweating", "hot flashes", "cold hands", "cold feet",
    "numbness", "tingling", "tremors", "shivering", "fainting", "seizures",
    "memory loss", "confusion", "difficulty concentrating", "sleep problems",
    "insomnia", "nightmares", "anxiety", "depression", "irritability",
    "general discomfort", "hives", "allergic reaction", "purple nails", "blue lips",
    "difficulty breathing"
]

# Synonym dictionary for symptoms
symptom_synonyms = {
    "pain": ["ache", "discomfort", "soreness", "tenderness"],
    "neck": ["cervical", "neck area"],
    "headache": ["migraine", "head pain"],
    "stomach ache": ["abdominal pain", "tummy ache"],
    "cough": ["dry cough", "wet cough"],
    "fatigue": ["weakness", "tiredness", "exhaustion"],
    "rash": ["skin rash", "redness", "hives", "bumps"],
}

# Expand keywords with synonyms
def expand_keywords_with_synonyms(valid_keywords, symptom_synonyms):
    expanded_keywords = set(valid_keywords)
    for synonyms in symptom_synonyms.values():
        expanded_keywords.update(synonyms)
    return list(expanded_keywords)

expanded_keywords = expand_keywords_with_synonyms(valid_keywords, symptom_synonyms)

# Check for fuzzy matches
def is_fuzzy_match(input_text, keywords, threshold=0.7):
    input_words = input_text.lower().split()
    for word in input_words:
        matches = get_close_matches(word, keywords, cutoff=threshold)
        if matches:
            return True
    return False

# Validate input
def is_valid_symptom(input_text, keywords, synonyms):
    input_text_lower = input_text.lower()
    for keyword in keywords:
        if keyword in input_text_lower:
            return True
    for base_symptom, related_terms in synonyms.items():
        for term in related_terms:
            if term in input_text_lower:
                return True
    if is_fuzzy_match(input_text, keywords):
        return True
    return False

# Map user input to standardized symptoms
def map_to_standard_symptom(input_text, synonyms):
    input_text_lower = input_text.lower()
    for base_symptom, related_terms in synonyms.items():
        if base_symptom in input_text_lower:
            return base_symptom
        for term in related_terms:
            if term in input_text_lower:
                return base_symptom
    return input_text

# Streamed response generator
def generate_response(input_text):
    model = ChatOllama(model="llama3.2:1b", base_url="http://localhost:11434/")
    response = model.invoke(input_text)
    return response.content

# Main heading
st.title("Hi, Welcome To MediBot !!")
st.subheader("I can provide potential health issues based on symptoms with recommendations for nearby healthcare or specialist doctors.")

# Custom CSS for UI
st.markdown("""
    <style>
        .user-message { font-size: 18px; color: black; }
        .assistant-message { font-size: 18px; color: black; }
        .streamlit-text-input input { font-size: 18px; color: black; }
    </style>
""", unsafe_allow_html=True)

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []
if "waiting_for_options" not in st.session_state:
    st.session_state.waiting_for_options = False

# Default assistant message
if len(st.session_state.messages) == 0:
    with st.chat_message("assistant"):
        st.markdown("Please provide me your symptoms.")

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input and processing
if not st.session_state.waiting_for_options:
    if prompt := st.chat_input("Enter here..."):
        if not is_valid_symptom(prompt, expanded_keywords, symptom_synonyms):
            with st.chat_message("assistant"):
                st.markdown("I couldn't recognize your symptom. Please describe any health-related issues you're experiencing.")
        else:
            standardized_symptom = map_to_standard_symptom(prompt, symptom_synonyms)
            st.session_state.messages.append({"role": "user", "content": prompt})
            with st.chat_message("user"):
                st.markdown(prompt)

            with st.chat_message("assistant"):
                response = generate_response(f"My symptom is {standardized_symptom}")
                st.markdown(response)

            st.session_state.messages.append({"role": "assistant", "content": response})
            st.session_state.waiting_for_options = True
else:
    with st.chat_message("assistant"):
        options = """
        **Please choose one of the following options:**
        1️⃣ **Basic help & Precautions**  
        2️⃣ **Nearby Healthcare Centers**  
        3️⃣ **Nearby Specialist Doctors**
        """
        st.markdown(options)

    if option := st.chat_input("Enter the number (1, 2, or 3):"):
        st.session_state.messages.append({"role": "user", "content": option})
        with st.chat_message("user"):
            st.markdown(option)

        if option == "1":
            result = generate_response
        elif option == "2":
            result = generate_response
        elif option == "3":
            result = generate_response
        else:
            result = "Invalid selection. Please choose 1, 2, or 3."

        with st.chat_message("assistant"):
            st.markdown(result)

        st.session_state.messages.append({"role": "assistant", "content": result})
        st.session_state.waiting_for_options = False
