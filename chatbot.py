#!/usr/bin/env python3
"""
AI Chatbot with NLP - CodTech Internship Project
Author: ANOOP
Date: August 2025

A sophisticated AI chatbot using Natural Language Processing libraries
(NLTK and spaCy) capable of answering user queries intelligently.
"""

import nltk
import spacy
import random
import string
import re
import pandas as pd
import numpy as np
from collections import Counter
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from textblob import TextBlob
import warnings
warnings.filterwarnings('ignore')

class NLPChatbot:
    def __init__(self):
        """Initialize the chatbot with NLP models and data"""
        self.download_nltk_data()
        self.load_spacy_model()
        self.setup_responses()
        self.conversation_history = []
        self.user_preferences = {}
        
    def download_nltk_data(self):
        """Download necessary NLTK data"""
        try:
            nltk.data.find('tokenizers/punkt')
        except LookupError:
            print("Downloading NLTK data...")
            nltk.download('punkt')
            nltk.download('wordnet')
            nltk.download('stopwords')
            nltk.download('vader_lexicon')
            nltk.download('omw-1.4')
            
    def load_spacy_model(self):
        """Load spaCy model for advanced NLP processing"""
        try:
            self.nlp = spacy.load("en_core_web_sm")
        except OSError:
            print("spaCy English model not found. Using basic text processing...")
            self.nlp = None
            
    def setup_responses(self):
        """Setup predefined responses and knowledge base"""
        self.greetings = [
            "Hello! How can I help you today?",
            "Hi there! What would you like to talk about?",
            "Greetings! I'm here to assist you.",
            "Hey! How can I be of service?",
            "Welcome! What can I do for you?"
        ]
        
        self.goodbye_responses = [
            "Goodbye! Have a great day!",
            "See you later! Take care!",
            "Bye! It was nice talking to you!",
            "Farewell! Come back anytime!",
            "Until next time! Stay safe!"
        ]
        
        # Knowledge base for specific topics
        self.knowledge_base = {
            "python": [
                "Python is a high-level programming language known for its simplicity and readability.",
                "Python was created by Guido van Rossum and first released in 1991.",
                "Python is widely used in web development, data science, AI, and automation.",
                "Some popular Python frameworks include Django, Flask, NumPy, and Pandas."
            ],
            "ai": [
                "Artificial Intelligence (AI) is the simulation of human intelligence in machines.",
                "AI includes machine learning, natural language processing, and computer vision.",
                "AI is used in various applications like chatbots, recommendation systems, and autonomous vehicles.",
                "The field of AI has grown rapidly with advances in deep learning and neural networks."
            ],
            "machine learning": [
                "Machine Learning is a subset of AI that enables computers to learn without explicit programming.",
                "Common ML algorithms include linear regression, decision trees, and neural networks.",
                "ML is used in applications like image recognition, speech processing, and predictive analytics.",
                "There are three main types: supervised, unsupervised, and reinforcement learning."
            ],
            "nlp": [
                "Natural Language Processing (NLP) helps computers understand and process human language.",
                "NLP techniques include tokenization, sentiment analysis, and named entity recognition.",
                "Popular NLP libraries include NLTK, spaCy, and Transformers.",
                "NLP is used in chatbots, translation services, and text analysis applications."
            ]
        }
        
        # Common questions and responses
        self.qa_pairs = {
            "how are you": "I'm doing well, thank you for asking! I'm here and ready to help you with any questions.",
            "what is your name": "I'm an AI chatbot created to help answer your questions and have conversations with you!",
            "what can you do": "I can answer questions, have conversations, analyze text sentiment, and provide information on various topics like programming, AI, and technology.",
            "who created you": "I was created as part of a CodTech internship project to demonstrate NLP capabilities.",
            "what time is it": "I don't have access to real-time data, but you can check your system clock for the current time.",
            "tell me a joke": "Why don't scientists trust atoms? Because they make up everything! 😄"
        }
        
    def preprocess_text(self, text):
        """Preprocess text for better analysis"""
        # Convert to lowercase
        text = text.lower()
        
        # Remove punctuation except sentence-ending punctuation
        text = re.sub(r'[^\w\s\.\!\?]', '', text)
        
        # Remove extra whitespace
        text = ' '.join(text.split())
        
        return text
        
    def get_sentiment(self, text):
        """Analyze sentiment of the text"""
        try:
            blob = TextBlob(text)
            polarity = blob.sentiment.polarity
            
            if polarity > 0.1:
                return "positive"
            elif polarity < -0.1:
                return "negative"
            else:
                return "neutral"
        except:
            return "neutral"
            
    def extract_entities(self, text):
        """Extract named entities from text using spaCy"""
        if self.nlp:
            doc = self.nlp(text)
            entities = [(ent.text, ent.label_) for ent in doc.ents]
            return entities
        return []
        
    def find_best_response(self, user_input):
        """Find the best response using various NLP techniques"""
        processed_input = self.preprocess_text(user_input)
        
        # Check for exact matches in Q&A pairs
        for question, answer in self.qa_pairs.items():
            if question in processed_input:
                return answer
                
        # Check for topic-based responses
        for topic, responses in self.knowledge_base.items():
            if topic in processed_input or any(word in processed_input for word in topic.split()):
                return random.choice(responses)
                
        # Use TF-IDF for similarity matching
        all_responses = []
        for responses in self.knowledge_base.values():
            all_responses.extend(responses)
        all_responses.extend(list(self.qa_pairs.values()))
        
        if all_responses:
            vectorizer = TfidfVectorizer(stop_words='english')
            tfidf_matrix = vectorizer.fit_transform([processed_input] + all_responses)
            similarity_scores = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:]).flatten()
            
            if max(similarity_scores) > 0.1:  # Threshold for relevance
                best_match_idx = similarity_scores.argmax()
                return all_responses[best_match_idx]
        
        # Default responses for unmatched queries
        default_responses = [
            "That's interesting! Could you tell me more about that?",
            "I'm not sure I fully understand. Could you rephrase that?",
            "That's a good question. What specific aspect would you like to know more about?",
            "I'd love to help you with that. Can you provide more details?",
            "That's an intriguing topic! What would you like to explore about it?"
        ]
        
        return random.choice(default_responses)
        
    def detect_intent(self, user_input):
        """Detect user intent from the input"""
        input_lower = user_input.lower()
        
        # Greeting intent
        greeting_keywords = ['hello', 'hi', 'hey', 'greetings', 'good morning', 'good afternoon', 'good evening']
        if any(keyword in input_lower for keyword in greeting_keywords):
            return "greeting"
            
        # Goodbye intent
        goodbye_keywords = ['bye', 'goodbye', 'see you', 'farewell', 'exit', 'quit']
        if any(keyword in input_lower for keyword in goodbye_keywords):
            return "goodbye"
            
        # Question intent
        question_keywords = ['what', 'how', 'why', 'where', 'when', 'who', 'which', '?']
        if any(keyword in input_lower for keyword in question_keywords):
            return "question"
            
        # Help intent
        help_keywords = ['help', 'assist', 'support', 'guide']
        if any(keyword in input_lower for keyword in help_keywords):
            return "help"
            
        return "general"
        
    def generate_response(self, user_input):
        """Generate appropriate response based on user input"""
        if not user_input.strip():
            return "I didn't catch that. Could you please say something?"
            
        # Detect intent
        intent = self.detect_intent(user_input)
        
        # Analyze sentiment
        sentiment = self.get_sentiment(user_input)
        
        # Extract entities
        entities = self.extract_entities(user_input)
        
        # Store conversation context
        self.conversation_history.append({
            'user_input': user_input,
            'intent': intent,
            'sentiment': sentiment,
            'entities': entities
        })
        
        # Generate response based on intent
        if intent == "greeting":
            response = random.choice(self.greetings)
        elif intent == "goodbye":
            response = random.choice(self.goodbye_responses)
        elif intent == "help":
            response = ("I can help you with various topics! You can ask me about:\n"
                       "• Programming (Python, AI, Machine Learning)\n"
                       "• Technology topics\n"
                       "• General questions\n"
                       "• Or just have a casual conversation!")
        else:
            response = self.find_best_response(user_input)
            
        # Add sentiment-aware response modification
        if sentiment == "negative":
            response = "I understand you might be feeling frustrated. " + response
        elif sentiment == "positive":
            response = "I'm glad you're in a good mood! " + response
            
        return response
        
    def get_conversation_stats(self):
        """Get statistics about the conversation"""
        if not self.conversation_history:
            return "No conversation history yet."
            
        total_messages = len(self.conversation_history)
        sentiments = [msg['sentiment'] for msg in self.conversation_history]
        sentiment_counts = Counter(sentiments)
        
        most_common_entities = []
        all_entities = []
        for msg in self.conversation_history:
            all_entities.extend([ent[0] for ent in msg['entities']])
            
        if all_entities:
            entity_counts = Counter(all_entities)
            most_common_entities = entity_counts.most_common(3)
            
        stats = f"""
Conversation Statistics:
• Total messages: {total_messages}
• Sentiment distribution: {dict(sentiment_counts)}
• Most mentioned entities: {[ent[0] for ent in most_common_entities]}
        """
        
        return stats.strip()

def main():
    """Main function to run the chatbot"""
    print("=" * 60)
    print("🤖 AI Chatbot with NLP - CodTech Internship Project")
    print("=" * 60)
    print("Hello! I'm an intelligent chatbot powered by NLP.")
    print("I can understand your questions and provide helpful responses.")
    print("Type 'quit', 'bye', or 'exit' to end our conversation.")
    print("Type 'stats' to see conversation statistics.")
    print("=" * 60)
    
    # Initialize chatbot
    chatbot = NLPChatbot()
    
    # Main conversation loop
    while True:
        try:
            user_input = input("\n🙋 You: ").strip()
            
            if not user_input:
                continue
                
            # Check for special commands
            if user_input.lower() in ['quit', 'bye', 'exit', 'goodbye']:
                print(f"\n🤖 Bot: {random.choice(chatbot.goodbye_responses)}")
                break
            elif user_input.lower() == 'stats':
                print(f"\n📊 {chatbot.get_conversation_stats()}")
                continue
                
            # Generate and display response
            response = chatbot.generate_response(user_input)
            print(f"\n🤖 Bot: {response}")
            
        except KeyboardInterrupt:
            print(f"\n\n🤖 Bot: {random.choice(chatbot.goodbye_responses)}")
            break
        except Exception as e:
            print(f"\n🤖 Bot: Sorry, I encountered an error: {str(e)}")
            print("Let's continue our conversation!")

if __name__ == "__main__":
    main()
