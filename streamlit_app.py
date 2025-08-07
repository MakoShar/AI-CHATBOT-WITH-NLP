#!/usr/bin/env python3
"""
Streamlit Interface for AI Chatbot with NLP
"""

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from collections import Counter
import plotly.express as px
import plotly.graph_objects as go
from chatbot import NLPChatbot
import datetime

# Configure page
st.set_page_config(
    page_title="AI Chatbot with NLP",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
    }
    
    .chat-message {
        padding: 1rem;
        border-radius: 10px;
        margin: 0.5rem 0;
        border-left: 4px solid;
    }
    
    .user-message {
        background-color: #e3f2fd;
        border-left-color: #2196f3;
    }
    
    .bot-message {
        background-color: #f3e5f5;
        border-left-color: #9c27b0;
    }
    
    .sentiment-positive {
        color: #4caf50;
    }
    
    .sentiment-negative {
        color: #f44336;
    }
    
    .sentiment-neutral {
        color: #ff9800;
    }
</style>
""", unsafe_allow_html=True)

# Initialize chatbot
@st.cache_resource
def get_chatbot():
    return NLPChatbot()

# Initialize session state
if 'chatbot' not in st.session_state:
    st.session_state.chatbot = get_chatbot()

if 'messages' not in st.session_state:
    st.session_state.messages = []

if 'conversation_history' not in st.session_state:
    st.session_state.conversation_history = []

# Header
st.markdown("""
<div class="main-header">
    <h1>🤖 AI Chatbot with NLP</h1>
    <p>CodTech Internship Project - Intelligent Conversation Assistant</p>
</div>
""", unsafe_allow_html=True)

# Sidebar
st.sidebar.title("🛠️ Features")
st.sidebar.markdown("""
**Capabilities:**
- 🧠 Natural Language Understanding
- 💭 Sentiment Analysis
- 🔍 Entity Extraction
- 📚 Knowledge Base Queries
- 📊 Conversation Analytics
""")

# Sidebar controls
st.sidebar.markdown("---")
st.sidebar.title("🎛️ Controls")

if st.sidebar.button("🗑️ Clear Chat"):
    st.session_state.messages = []
    st.session_state.conversation_history = []
    st.session_state.chatbot.conversation_history = []
    st.rerun()

show_analytics = st.sidebar.checkbox("📊 Show Analytics", value=True)
show_entities = st.sidebar.checkbox("🏷️ Show Entities", value=False)

# Main chat interface
col1, col2 = st.columns([2, 1] if show_analytics else [1, 0])

with col1:
    st.header("💬 Chat Interface")
    
    # Chat container
    chat_container = st.container()
    
    with chat_container:
        # Display messages
        for message in st.session_state.messages:
            if message["role"] == "user":
                st.markdown(f"""
                <div class="chat-message user-message">
                    <strong>🙋 You:</strong> {message["content"]}
                    <br><small>{message.get("timestamp", "")}</small>
                </div>
                """, unsafe_allow_html=True)
            else:
                sentiment_class = f"sentiment-{message.get('sentiment', 'neutral')}"
                sentiment_emoji = {"positive": "😊", "negative": "😞", "neutral": "😐"}.get(message.get('sentiment', 'neutral'), "😐")
                
                entities_text = ""
                if show_entities and message.get('entities'):
                    entities_text = f"<br><small>🏷️ Entities: {', '.join([f'{ent[0]} ({ent[1]})' for ent in message['entities']])}</small>"
                
                st.markdown(f"""
                <div class="chat-message bot-message">
                    <strong>🤖 Bot:</strong> {message["content"]}
                    <br><small>{message.get("timestamp", "")} | 
                    <span class="{sentiment_class}">{sentiment_emoji} {message.get('sentiment', 'neutral').title()}</span></small>
                    {entities_text}
                </div>
                """, unsafe_allow_html=True)

    # Chat input
    st.markdown("---")
    user_input = st.text_input("💭 Type your message:", key="user_input", placeholder="Ask me anything...")
    
    col_send, col_examples = st.columns([1, 2])
    
    with col_send:
        if st.button("📤 Send", type="primary") or user_input:
            if user_input.strip():
                # Add user message
                timestamp = datetime.datetime.now().strftime("%H:%M:%S")
                st.session_state.messages.append({
                    "role": "user",
                    "content": user_input,
                    "timestamp": timestamp
                })
                
                # Get bot response
                bot_response = st.session_state.chatbot.generate_response(user_input)
                sentiment = st.session_state.chatbot.get_sentiment(user_input)
                entities = st.session_state.chatbot.extract_entities(user_input)
                
                # Add bot message
                st.session_state.messages.append({
                    "role": "bot",
                    "content": bot_response,
                    "sentiment": sentiment,
                    "entities": entities,
                    "timestamp": timestamp
                })
                
                # Update conversation history
                st.session_state.conversation_history.append({
                    "user_input": user_input,
                    "bot_response": bot_response,
                    "sentiment": sentiment,
                    "entities": entities,
                    "timestamp": timestamp
                })
                
                st.rerun()
    
    with col_examples:
        st.markdown("**💡 Try these examples:**")
        example_buttons = st.columns(3)
        
        with example_buttons[0]:
            if st.button("👋 Hello"):
                st.session_state.user_input = "Hello!"
                st.rerun()
        
        with example_buttons[1]:
            if st.button("🐍 Python"):
                st.session_state.user_input = "Tell me about Python programming"
                st.rerun()
        
        with example_buttons[2]:
            if st.button("🤖 AI"):
                st.session_state.user_input = "What is artificial intelligence?"
                st.rerun()

# Analytics panel
if show_analytics and col2:
    with col2:
        st.header("📊 Analytics")
        
        if st.session_state.conversation_history:
            # Sentiment analysis chart
            sentiments = [msg["sentiment"] for msg in st.session_state.conversation_history]
            sentiment_counts = Counter(sentiments)
            
            if sentiment_counts:
                st.subheader("😊 Sentiment Distribution")
                
                # Create pie chart
                fig = px.pie(
                    values=list(sentiment_counts.values()),
                    names=list(sentiment_counts.keys()),
                    color_discrete_map={
                        'positive': '#4caf50',
                        'negative': '#f44336',
                        'neutral': '#ff9800'
                    }
                )
                st.plotly_chart(fig, use_container_width=True)
            
            # Message count over time
            st.subheader("📈 Conversation Flow")
            df = pd.DataFrame(st.session_state.conversation_history)
            df['message_count'] = range(1, len(df) + 1)
            
            fig = px.line(df, x='message_count', y='message_count', 
                         title="Messages Over Time",
                         labels={'message_count': 'Message Number'})
            st.plotly_chart(fig, use_container_width=True)
            
            # Entity analysis
            st.subheader("🏷️ Entities Mentioned")
            all_entities = []
            for msg in st.session_state.conversation_history:
                all_entities.extend([ent[0] for ent in msg.get('entities', [])])
            
            if all_entities:
                entity_counts = Counter(all_entities)
                most_common = entity_counts.most_common(5)
                
                entities_df = pd.DataFrame(most_common, columns=['Entity', 'Count'])
                fig = px.bar(entities_df, x='Count', y='Entity', orientation='h',
                           title="Most Mentioned Entities")
                st.plotly_chart(fig, use_container_width=True)
            else:
                st.info("No entities extracted yet.")
            
            # Statistics
            st.subheader("📊 Statistics")
            st.metric("Total Messages", len(st.session_state.conversation_history))
            st.metric("Unique Entities", len(set(all_entities)))
            
            if sentiments:
                most_common_sentiment = max(sentiment_counts, key=sentiment_counts.get)
                st.metric("Dominant Sentiment", most_common_sentiment.title())
                
        else:
            st.info("Start chatting to see analytics!")

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #666; padding: 1rem;">
    <p>🚀 Built with Streamlit | 🧠 Powered by NLTK & spaCy | 💻 CodTech Internship Project</p>
</div>
""", unsafe_allow_html=True)
