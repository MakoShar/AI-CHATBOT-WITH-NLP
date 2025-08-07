# 🚀 Quick Start Guide - AI Chatbot with NLP

## Running the Project

### Option 1: Using Virtual Environment (Recommended)

1. **Activate the virtual environment:**
   ```powershell
   .venv\Scripts\Activate.ps1
   ```

2. **Run any interface:**
   ```powershell
   # Command Line Interface
   python chatbot.py
   
   # Web Interface
   python web_app.py
   
   # Streamlit Dashboard
   streamlit run streamlit_app.py
   
   # Demonstration
   python demo_examples.py
   ```

### Option 2: Direct Execution (Alternative)

If you can't activate the virtual environment, use the full path:

```powershell
# Web Interface
& "C:/Users/ANOOP/Documents/Code/Python/CodTech intern/AI CHATBOT With NLP/.venv/Scripts/python.exe" web_app.py

# Command Line Interface
& "C:/Users/ANOOP/Documents/Code/Python/CodTech intern/AI CHATBOT With NLP/.venv/Scripts/python.exe" chatbot.py

# Streamlit Dashboard
& "C:/Users/ANOOP/Documents/Code/Python/CodTech intern/AI CHATBOT With NLP/.venv/Scripts/streamlit.exe" run streamlit_app.py

# Demonstration
& "C:/Users/ANOOP/Documents/Code/Python/CodTech intern/AI CHATBOT With NLP/.venv/Scripts/python.exe" demo_examples.py
```

## 🌐 Web Interface

**Status: ✅ RUNNING**
- URL: http://localhost:5000
- Features: Real-time chat, sentiment analysis, statistics

## 📊 Streamlit Dashboard

To run the interactive dashboard:
```powershell
& "C:/Users/ANOOP/Documents/Code/Python/CodTech intern/AI CHATBOT With NLP/.venv/Scripts/streamlit.exe" run streamlit_app.py
```

## 🛠️ Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'nltk'"
**Solution:** Use the virtual environment Python instead of system Python

### Issue: Virtual environment not activating
**Solution:** Use the direct execution method with full paths

### Issue: Port already in use
**Solution:** Close other applications using port 5000 or change the port in web_app.py

## 🎉 Project Status

✅ **Core Chatbot:** Fully functional with NLP capabilities
✅ **Web Interface:** Running on http://localhost:5000  
✅ **All Dependencies:** Installed and configured
✅ **Documentation:** Complete with examples

**Ready to use!** 🚀
