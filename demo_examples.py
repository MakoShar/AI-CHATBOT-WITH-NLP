#!/usr/bin/env python3
"""
Demo Examples for AI Chatbot with NLP
Demonstrates various features and capabilities
"""

from chatbot import NLPChatbot
import time

def demo_basic_conversation():
    """Demonstrate basic conversation capabilities"""
    print("🎬 DEMO 1: Basic Conversation")
    print("=" * 50)
    
    chatbot = NLPChatbot()
    
    test_messages = [
        "Hello!",
        "How are you?",
        "What can you do?",
        "Tell me about Python",
        "What is machine learning?",
        "I'm feeling excited about learning AI!",
        "Thanks for the help!",
        "Goodbye!"
    ]
    
    for message in test_messages:
        print(f"\n🙋 User: {message}")
        response = chatbot.generate_response(message)
        print(f"🤖 Bot: {response}")
        time.sleep(1)
    
    print(f"\n📊 {chatbot.get_conversation_stats()}")

def demo_sentiment_analysis():
    """Demonstrate sentiment analysis capabilities"""
    print("\n\n🎬 DEMO 2: Sentiment Analysis")
    print("=" * 50)
    
    chatbot = NLPChatbot()
    
    test_messages = [
        ("I love this chatbot! It's amazing!", "positive"),
        ("I'm feeling frustrated with my code today", "negative"), 
        ("The weather is okay today", "neutral"),
        ("This is the best day ever! I'm so happy!", "positive"),
        ("I hate when my program crashes", "negative"),
        ("Let me think about that question", "neutral")
    ]
    
    for message, expected in test_messages:
        sentiment = chatbot.get_sentiment(message)
        emoji = "😊" if sentiment == "positive" else "😞" if sentiment == "negative" else "😐"
        print(f"\n💭 Message: '{message}'")
        print(f"📊 Sentiment: {sentiment.upper()} {emoji} (Expected: {expected})")

def demo_entity_extraction():
    """Demonstrate entity extraction capabilities"""
    print("\n\n🎬 DEMO 3: Entity Extraction")
    print("=" * 50)
    
    chatbot = NLPChatbot()
    
    test_messages = [
        "I live in New York and work at Google",
        "My name is John Smith and I was born on January 15, 1990",
        "Apple Inc. was founded by Steve Jobs in California",
        "I'm traveling to Paris next Friday with Microsoft team",
        "Barack Obama was the president of United States"
    ]
    
    for message in test_messages:
        entities = chatbot.extract_entities(message)
        print(f"\n💭 Message: '{message}'")
        if entities:
            print("🏷️  Entities found:")
            for entity, label in entities:
                print(f"   • {entity} ({label})")
        else:
            print("🏷️  No entities found")

def demo_intent_detection():
    """Demonstrate intent detection capabilities"""
    print("\n\n🎬 DEMO 4: Intent Detection")
    print("=" * 50)
    
    chatbot = NLPChatbot()
    
    test_messages = [
        ("Hello there!", "greeting"),
        ("Good morning!", "greeting"),
        ("What is Python?", "question"),
        ("How do I install packages?", "question"),
        ("Can you help me?", "help"),
        ("I need assistance", "help"),
        ("Goodbye!", "goodbye"),
        ("See you later", "goodbye"),
        ("I think Python is great", "general")
    ]
    
    for message, expected in test_messages:
        intent = chatbot.detect_intent(message)
        print(f"\n💭 Message: '{message}'")
        print(f"🎯 Intent: {intent.upper()} (Expected: {expected})")

def demo_knowledge_base():
    """Demonstrate knowledge base responses"""
    print("\n\n🎬 DEMO 5: Knowledge Base")
    print("=" * 50)
    
    chatbot = NLPChatbot()
    
    topics = [
        "Tell me about Python programming",
        "What is artificial intelligence?", 
        "Explain machine learning",
        "What is natural language processing?",
        "How does NLP work?",
        "What are Python frameworks?"
    ]
    
    for topic in topics:
        print(f"\n🙋 User: {topic}")
        response = chatbot.generate_response(topic)
        print(f"🤖 Bot: {response}")

def demo_conversation_flow():
    """Demonstrate conversation flow and context"""
    print("\n\n🎬 DEMO 6: Conversation Flow")
    print("=" * 50)
    
    chatbot = NLPChatbot()
    
    conversation = [
        "Hi there!",
        "I'm new to programming",
        "What programming language should I learn?",
        "Tell me more about Python",
        "How do I get started?",
        "That sounds great!",
        "Thank you for your help",
        "Bye!"
    ]
    
    for i, message in enumerate(conversation, 1):
        print(f"\n--- Turn {i} ---")
        print(f"🙋 User: {message}")
        response = chatbot.generate_response(message)
        print(f"🤖 Bot: {response}")
        
        # Show sentiment for each turn
        sentiment = chatbot.get_sentiment(message)
        print(f"📊 Sentiment: {sentiment}")

def demo_advanced_features():
    """Demonstrate advanced features"""
    print("\n\n🎬 DEMO 7: Advanced Features")
    print("=" * 50)
    
    chatbot = NLPChatbot()
    
    # Complex query with multiple aspects
    complex_query = "I'm working on a Python project about machine learning and AI, but I'm feeling confused about NLP libraries like NLTK and spaCy. Can you help me understand the differences?"
    
    print(f"🙋 User: {complex_query}")
    
    # Analyze all aspects
    sentiment = chatbot.get_sentiment(complex_query)
    entities = chatbot.extract_entities(complex_query)
    intent = chatbot.detect_intent(complex_query)
    response = chatbot.generate_response(complex_query)
    
    print(f"\n🤖 Bot: {response}")
    print(f"\n📊 Analysis:")
    print(f"   • Sentiment: {sentiment}")
    print(f"   • Intent: {intent}")
    print(f"   • Entities: {[f'{ent[0]} ({ent[1]})' for ent in entities]}")

def run_all_demos():
    """Run all demo functions"""
    print("🚀 AI CHATBOT WITH NLP - COMPREHENSIVE DEMO")
    print("=" * 60)
    print("This demo showcases all the NLP capabilities of the chatbot")
    print("=" * 60)
    
    demos = [
        demo_basic_conversation,
        demo_sentiment_analysis, 
        demo_entity_extraction,
        demo_intent_detection,
        demo_knowledge_base,
        demo_conversation_flow,
        demo_advanced_features
    ]
    
    for i, demo in enumerate(demos, 1):
        try:
            demo()
            if i < len(demos):
                input(f"\n⏯️  Press Enter to continue to Demo {i+1}...")
        except KeyboardInterrupt:
            print("\n\n👋 Demo interrupted by user")
            break
        except Exception as e:
            print(f"\n❌ Error in demo: {e}")
    
    print("\n\n🎉 Demo completed!")
    print("✨ Try running the different interfaces:")
    print("   • python chatbot.py          (CLI)")
    print("   • python web_app.py          (Web Interface)")
    print("   • streamlit run streamlit_app.py  (Dashboard)")

if __name__ == "__main__":
    run_all_demos()
