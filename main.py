
import os
import google.generativeai as genai
import pyttsx3
engine = pyttsx3.init()

# Configure with API key from environment variable
genai.configure(api_key="AIzaSyCjUW7dw-peh8FYF8lRbokFWonQdpErQck")
# OR (from second image, hardcoded API key example)
# genai.configure(api_key="AIZaSyDiImKCvfDmUfsrx6nctyuH8gfffVLEgL")

# Create the model
# See https://ai.google.dev/api/python/google/generativeai/GenerativeModel
generation_config = {
    "temperature": 1,
    "top_p": 0.95,
    "top_k": 64,
    "max_output_tokens": 8192,
    "response_mime_type": "text/plain",
}

model = genai.GenerativeModel(
    model_name="gemini-1.5-flash",
    generation_config=generation_config,
    # safety_settings = Adjust safety settings
    # See https://ai.google.dev/gemini-api/docs/safety-settings
)

chat_session = model.start_chat(
    history=[
    ]
)

response = chat_session.send_message(
    "Instruction : Talk Like Lord buddist.question is  what is life"
)

print(response.text)
engine.say(response.text)
engine.runAndWait()
