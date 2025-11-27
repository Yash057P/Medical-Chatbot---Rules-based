import re
from google import genai

API_KEY = "Your api key"
client = genai.Client(api_key=API_KEY)
model_name = "gemini-2.5-flash"

chat = client.chats.create(model=model_name)

rules = {
    r"(.*)emergency(.*)": "🚨 Please call your local emergency number immediately!",
    r"(.*)fever(.*)": "For fever, drink plenty of water, rest, and take paracetamol if needed. If it lasts more than 3 days, see a doctor.",
    r"(.*)headache(.*)": "Try drinking water and resting. Persistent headaches should be checked by a physician.",
    r"hi|hello|hey": "Hello! I am your AI Medical Assistant. How can I help?",
    r"(.*)stomach pain(.*)": "For stomach pain, avoid solid food for a few hours and drink clear fluids. If pain is severe or persistent, seek medical advice.",
    r"(.*)cough(.*)": "A cough can be soothed with honey and warm fluids. If it lasts more than a week or is severe, consult a healthcare provider.",
    r"(.*)cold(.*)": "For a common cold, rest, stay hydrated, and consider over-the-counter remedies. If symptoms worsen, see a doctor.",
    r"(.*)flu(.*)": "Flu symptoms can be managed with rest, fluids, and over-the-counter medications. If you have difficulty breathing or chest pain, seek medical help.",
    r"(.*)allergy|allergic(.*)": "For allergies, avoid known triggers and consider antihistamines. If you experience severe reactions, seek emergency care.",
    r"(.*)diarrhea(.*)": "Stay hydrated with oral rehydration solutions. If diarrhea persists for more than 2 days or is severe, see a healthcare provider.",
    r"(.*)nausea(.*)": "For nausea, try eating small, bland meals and avoid strong odors. If it persists, consult a doctor.",
    r"(.*)pain(.*)": "For pain relief, consider over-the-counter painkillers and rest. If pain is severe or persistent, seek medical advice.",
    r"(.*)anxiety|anxious(.*)": "For anxiety, practice deep breathing and mindfulness. If it interferes with daily life, consider speaking to a mental health professional.",
    r"(.*)help(.*)": "Sure! You can ask me about symptoms, remedies, or general health queries."
}

def pattern_response(user_input):
    """Check if user input matches any rule."""
    for pattern, response in rules.items():
        if re.search(pattern, user_input.lower()):
            return response
    return None 

print("Medical Chatbot 🤖: Hello! Type 'bye' to exit.")
user_input=[]
while True:
    user_input = input("You: ")
    if user_input.lower() in ["bye", "exit", "quit"]:
        print("Chatbot: Take care! Wishing you good health. 👋")
        break
    
    x = "Keep the answer concise and very short like in one line."
    user_input.append(x)
    rule_based_reply = pattern_response(user_input)
    if rule_based_reply:
        print("Chatbot:", rule_based_reply)
    else:
        resp = chat.send_message(user_input)
        print("Chatbot:", resp.text)


