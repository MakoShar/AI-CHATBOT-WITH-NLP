#!/usr/bin/env python3
"""
Project Verification Script
Checks all components of the AI Chatbot with NLP project
"""

import sys
import importlib
import subprocess

def check_imports():
    """Check if all required packages are installed"""
    print("🔍 Checking Python packages...")
    
    required_packages = [
        'nltk', 'spacy', 'sklearn', 'textblob', 
        'flask', 'streamlit', 'pandas', 'numpy', 
        'matplotlib', 'plotly'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            importlib.import_module(package)
            print(f"✅ {package}")
        except ImportError:
            print(f"❌ {package}")
            missing_packages.append(package)
    
    if missing_packages:
        print(f"\n⚠️  Missing packages: {', '.join(missing_packages)}")
        return False
    else:
        print("\n✅ All packages installed successfully!")
        return True

def check_nltk_data():
    """Check if NLTK data is downloaded"""
    print("\n🔍 Checking NLTK data...")
    
    try:
        import nltk
        required_data = ['punkt', 'wordnet', 'stopwords', 'vader_lexicon']
        
        for data in required_data:
            try:
                nltk.data.find(f'tokenizers/{data}')
                print(f"✅ {data}")
            except LookupError:
                try:
                    nltk.data.find(f'corpora/{data}')
                    print(f"✅ {data}")
                except LookupError:
                    try:
                        nltk.data.find(f'sentiment/{data}')
                        print(f"✅ {data}")
                    except LookupError:
                        print(f"❌ {data}")
                        return False
        
        print("✅ All NLTK data available!")
        return True
        
    except Exception as e:
        print(f"❌ Error checking NLTK data: {e}")
        return False

def check_spacy_model():
    """Check if spaCy English model is installed"""
    print("\n🔍 Checking spaCy model...")
    
    try:
        import spacy
        nlp = spacy.load("en_core_web_sm")
        print("✅ en_core_web_sm model loaded successfully!")
        return True
    except OSError:
        print("❌ en_core_web_sm model not found")
        print("   Run: python -m spacy download en_core_web_sm")
        return False
    except Exception as e:
        print(f"❌ Error loading spaCy model: {e}")
        return False

def check_chatbot_functionality():
    """Test basic chatbot functionality"""
    print("\n🔍 Testing chatbot functionality...")
    
    try:
        from chatbot import NLPChatbot
        
        bot = NLPChatbot()
        print("✅ Chatbot initialized successfully!")
        
        # Test basic response
        response = bot.generate_response("Hello!")
        if response:
            print("✅ Response generation working!")
        else:
            print("❌ Response generation failed!")
            return False
            
        # Test sentiment analysis
        sentiment = bot.get_sentiment("I love this chatbot!")
        if sentiment in ['positive', 'negative', 'neutral']:
            print("✅ Sentiment analysis working!")
        else:
            print("❌ Sentiment analysis failed!")
            return False
            
        print("✅ Core chatbot functionality verified!")
        return True
        
    except Exception as e:
        print(f"❌ Error testing chatbot: {e}")
        return False

def check_files():
    """Check if all project files exist"""
    print("\n🔍 Checking project files...")
    
    import os
    
    required_files = [
        'chatbot.py',
        'web_app.py', 
        'streamlit_app.py',
        'demo_examples.py',
        'requirements.txt',
        'README.md',
        'PROJECT_SUMMARY.md',
        'templates/index.html'
    ]
    
    missing_files = []
    
    for file in required_files:
        if os.path.exists(file):
            print(f"✅ {file}")
        else:
            print(f"❌ {file}")
            missing_files.append(file)
    
    if missing_files:
        print(f"\n⚠️  Missing files: {', '.join(missing_files)}")
        return False
    else:
        print("\n✅ All project files present!")
        return True

def main():
    """Main verification function"""
    print("🚀 AI CHATBOT WITH NLP - PROJECT VERIFICATION")
    print("=" * 60)
    
    all_checks = [
        check_files(),
        check_imports(),
        check_nltk_data(),
        check_spacy_model(),
        check_chatbot_functionality()
    ]
    
    print("\n" + "=" * 60)
    
    if all(all_checks):
        print("🎉 PROJECT VERIFICATION SUCCESSFUL!")
        print("✅ All components are working correctly!")
        print("\n🚀 Ready to run:")
        print("   • python chatbot.py              (CLI Interface)")
        print("   • python web_app.py              (Web Interface)")
        print("   • streamlit run streamlit_app.py  (Dashboard)")
        print("   • python demo_examples.py        (Demonstrations)")
    else:
        print("⚠️  PROJECT VERIFICATION FAILED!")
        print("❌ Some components need attention.")
        print("   Please check the errors above and fix them.")
    
    print("\n" + "=" * 60)

if __name__ == "__main__":
    main()
