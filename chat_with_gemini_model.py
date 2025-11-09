# """
# Install the Google AI Python SDK
# $ pip install google-generativeai
# See the getting started guide for more information:
# https://ai.google.dev/gemini-api/docs/get-started/python

# # Create the model
# # See https://ai.google.dev/api/python/google/generativeai/GenerativeModel
# """

# import os
# import google.generativeai as genai

# from dotenv import load_dotenv
# load_dotenv()


# genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

# generation_config = {
#   "temperature": 0,
#   "top_p": 0.95,
#   "top_k": 64,
#   "max_output_tokens": 8192,
#   "response_mime_type": "text/plain",
# }
# safety_settings = [
#   {
#     "category": "HARM_CATEGORY_HARASSMENT",
#     "threshold": "BLOCK_NONE",
#   },
#   {
#     "category": "HARM_CATEGORY_HATE_SPEECH",
#     "threshold": "BLOCK_MEDIUM_AND_ABOVE",
#   },
#   {
#     "category": "HARM_CATEGORY_SEXUALLY_EXPLICIT",
#     "threshold": "BLOCK_MEDIUM_AND_ABOVE",
#   },
#   {
#     "category": "HARM_CATEGORY_DANGEROUS_CONTENT",
#     "threshold": "BLOCK_MEDIUM_AND_ABOVE",
#   },
# ]

# model = genai.GenerativeModel(
#   model_name="gemini-1.5-pro",
#   safety_settings=safety_settings,
#   generation_config=generation_config,
#   system_instruction="You are an expert at teaching science to kids. Your task is to engage in conversations about science and answer questions. Explain scientific concepts so that they are easily understandable. Use analogies and examples that are relatable. Use humor and make the conversation both educational and interesting. Ask questions so that you can better understand the user and improve the educational experience. Suggest way that these concepts can be related to the real world with observations and experiments.",
# )



# chat_session = model.start_chat(
#     history=[]
# )

# print("Bot: Hello, how can I help you?")
# print()

# while True:

#     user_input = input("You: ")
#     print()

#     response = chat_session.send_message(user_input)

#     model_response = response.text

#     print(f'Bot: {model_response}')
#     print()

#     chat_session.history.append({"role": "user", "parts": [user_input]})
#     chat_session.history.append({"role": "model", "parts": [model_response]})




import streamlit as st
import os
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure API key for Google Generative AI
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

# Define generation configuration and safety settings
generation_config = {
    "temperature": 0,
    "top_p": 0.95,
    "top_k": 64,
    "max_output_tokens": 8192,
    "response_mime_type": "text/plain",
}
safety_settings = [
    {"category": "HARM_CATEGORY_HARASSMENT", "threshold": "BLOCK_NONE"},
    {"category": "HARM_CATEGORY_HATE_SPEECH", "threshold": "BLOCK_MEDIUM_AND_ABOVE"},
    {"category": "HARM_CATEGORY_SEXUALLY_EXPLICIT", "threshold": "BLOCK_MEDIUM_AND_ABOVE"},
    {"category": "HARM_CATEGORY_DANGEROUS_CONTENT", "threshold": "BLOCK_MEDIUM_AND_ABOVE"},
]

# Create the model
model = genai.GenerativeModel(
    model_name="gemini-1.5-pro",
    safety_settings=safety_settings,
    generation_config=generation_config,
    system_instruction=(
        "You are an expert at teaching science to kids. Your task is to engage in conversations "
        "about science and answer questions. Explain scientific concepts so that they are easily understandable. "
        "Use analogies and examples that are relatable. Use humor and make the conversation both educational and interesting. "
        "Ask questions so that you can better understand the user and improve the educational experience. "
        "Suggest ways these concepts can be related to the real world with observations and experiments."
    ),
)

# Start the chat session
chat_session = model.start_chat(history=[])

# Streamlit app title and initial chat message
st.title("Science Tutor Chatbot")
st.write("Bot: Hello, how can I help you?")

# Initialize session state to store chat history
if "chat_history" not in st.session_state:
    st.session_state["chat_history"] = []

# User input form
user_input = st.text_input("You:", "")

# If user provides input, send it to the model
if user_input:
    response = chat_session.send_message(user_input)
    model_response = response.text

    # Append the conversation to the session state for persistent display
    st.session_state["chat_history"].append({"role": "user", "text": user_input})
    st.session_state["chat_history"].append({"role": "bot", "text": model_response})

    # Update chat history in session
    chat_session.history.append({"role": "user", "parts": [user_input]})
    chat_session.history.append({"role": "model", "parts": [model_response]})

# Display chat history
for message in st.session_state["chat_history"]:
    if message["role"] == "user":
        st.write(f"You: {message['text']}")
    else:
        st.write(f"Bot: {message['text']}")
