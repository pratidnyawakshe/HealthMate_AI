
import re
from knowledge_base import search_health_knowledge


# --------------------------------------------------
# EMERGENCY KEYWORD DETECTION
# --------------------------------------------------

EMERGENCY_KEYWORDS = [
    "cannot breathe",
    "can't breathe",
    "difficulty breathing",
    "severe chest pain",
    "chest pain",
    "unconscious",
    "not responding",
    "severe bleeding",
    "stroke symptoms",
    "suicidal",
    "overdose",
    "seizure",
    "choking"
]


# --------------------------------------------------
# TEXT NORMALIZATION
# --------------------------------------------------

def normalize_text(message):

    message = message.lower().strip()

    message = re.sub(r"[^\w\s]", " ", message)

    message = re.sub(r"\s+", " ", message)

    return message


# --------------------------------------------------
# MAIN CHATBOT RESPONSE ENGINE
# --------------------------------------------------

def get_bot_response(user_message):

    message = normalize_text(user_message)

    if not message:
        return "Please type a healthcare question so I can help you."

    # Emergency response
    if any(keyword in message for keyword in EMERGENCY_KEYWORDS):

        return """
🚨 **POTENTIAL MEDICAL EMERGENCY**

Your message may describe a serious medical emergency.

- Contact emergency services immediately.
- In India, call **112** for emergency assistance.
- Do not wait for an online chatbot response.
- Follow instructions from emergency professionals.

HealthMate AI cannot assess or manage emergencies.
"""

    # Greetings
    greetings = [
        "hi", "hello", "hey", "good morning",
        "good afternoon", "good evening"
    ]

    if message in greetings:

        return """
👋 **Hello! Welcome to HealthMate AI.**

I'm your healthcare information assistant.

I can help you explore:

- 🌡️ Symptoms and common conditions
- 🚑 First aid and safety
- 🥗 Nutrition and healthy diet
- 💧 Hydration
- 🏃 Fitness and exercise
- 😴 Sleep and wellness
- 🧠 Mental wellness

What would you like to learn about?
"""

    # Thanks
    if any(word in message for word in [
        "thank you", "thanks", "thank"
    ]):

        return """
😊 You're welcome!

Take care of your health and stay well.

Feel free to ask me another healthcare question!
"""

    # Help
    if message in ["help", "what can you do", "topics", "menu"]:

        return """
### 📚 HealthMate AI – Available Topics

1. Fever and headache
2. Cold, cough and sore throat
3. Diabetes and blood pressure
4. Nutrition and hydration
5. Exercise and fitness
6. Sleep and mental wellness
7. First aid and burns
8. Hygiene and oral health
9. Eye health and allergies
10. Constipation and diarrhea

Ask me anything about these topics!
"""

    # Search knowledge database
    result = search_health_knowledge(message)

    if result:

        return result["answer"]

    # Default response
    return """
🤔 **I couldn't find a matching answer.**

I am still learning!

Try asking questions such as:

- What are the symptoms of fever?
- How can I maintain healthy nutrition?
- What should I do for a minor burn?
- How can I improve my sleep?
- What is diabetes?
- Tell me about first aid.

You can also type **help** to see all available topics.

*For personal medical concerns, consult a qualified healthcare professional.*
"""


