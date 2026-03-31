from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Predefined intents and responses
INTENTS = {
    "greeting": {
        "examples": ["hello", "hi", "hey", "good morning", "good evening", "howdy", "wassup"],
        "response": "Hi Shaheem! How can I help you today?"
    },
    "identity": {
        "examples": ["what is your name", "who are you", "your name", "tell me your name", "what do I call you"],
        "response": "I'm your AI chatbot created by Shaheem!"
    },
    "farewell": {
        "examples": ["bye", "goodbye", "see you later", "catch you later", "bye bye", "exit", "quit"],
        "response": "Goodbye! Have a great day!"
    }
}

# Compile training data
intent_keys = []
training_sentences = []

for intent, data in INTENTS.items():
    for example in data["examples"]:
        training_sentences.append(example)
        intent_keys.append(intent)

# Initialize vectorizer and fit on training data
vectorizer = TfidfVectorizer(stop_words=None)
tfidf_matrix = vectorizer.fit_transform(training_sentences)

def get_chat_response(user_message):
    if not user_message.strip():
        return "Please send a message!"
        
    query_vec = vectorizer.transform([user_message.lower()])
    cosine_sim = cosine_similarity(query_vec, tfidf_matrix).flatten()
    
    best_match_idx = cosine_sim.argmax()
    best_score = cosine_sim[best_match_idx]
    
    # Threshold for recognizing an intent
    if best_score > 0.2:
        matched_intent = intent_keys[best_match_idx]
        return INTENTS[matched_intent]["response"]
    else:
        return "I'm still learning, but I'm here to help!"
