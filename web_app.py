#!/usr/bin/env python3
"""
Flask Web Interface for AI Chatbot with NLP
"""

from flask import Flask, render_template, request, jsonify
from chatbot import NLPChatbot
import json
import datetime

app = Flask(__name__)
chatbot = NLPChatbot()

@app.route('/')
def index():
    """Render the main chat interface"""
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    """Handle chat messages via AJAX"""
    try:
        data = request.get_json()
        user_message = data.get('message', '').strip()
        
        if not user_message:
            return jsonify({'error': 'Empty message'}), 400
            
        # Generate response
        bot_response = chatbot.generate_response(user_message)
        
        # Get sentiment analysis
        sentiment = chatbot.get_sentiment(user_message)
        
        # Extract entities
        entities = chatbot.extract_entities(user_message)
        
        response_data = {
            'bot_response': bot_response,
            'sentiment': sentiment,
            'entities': entities,
            'timestamp': datetime.datetime.now().strftime('%H:%M:%S')
        }
        
        return jsonify(response_data)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/stats')
def stats():
    """Get conversation statistics"""
    try:
        stats = chatbot.get_conversation_stats()
        return jsonify({'stats': stats})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/clear')
def clear():
    """Clear conversation history"""
    try:
        chatbot.conversation_history = []
        return jsonify({'message': 'Conversation history cleared'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    print("Starting AI Chatbot Web Interface...")
    print("Open your browser and go to: http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)
