"""
🚀 QUICK START GUIDE - CampusAI Bot

Follow these steps to get your bot running in 5 minutes!
"""

print("""
╔═══════════════════════════════════════════════════════╗
║      🎓 CampusAI Bot - Quick Start Guide              ║
║     Hybrid NLP (TF-IDF + LSTM + Lemmatization)       ║
╚═══════════════════════════════════════════════════════╝

📋 STEP 1: Install Dependencies
───────────────────────────────
Command:
  pip install -r requirements.txt

What it installs:
  ✓ streamlit (Web UI)
  ✓ pandas (Data handling)
  ✓ scikit-learn (TF-IDF)
  ✓ tensorflow & keras (LSTM)
  ✓ nltk (Lemmatization)
  ✓ langdetect (Language detection)

Time: ~2-3 minutes

───────────────────────────────────────────────────────

📚 STEP 2: Prepare Your FAQ Data
──────────────────────────────
File: data/faqs.csv

Format (CSV with 3 columns):
  
  question,answer,category
  "What is B.Tech fee?","Fee is ₹2 Lakh per year","Fees"
  "Do you have hostel?","Yes, separate hostels","Hostel"
  "Admission process?","Apply online, submit docs","Admissions"

Minimum Required:
  - 20 questions for decent TF-IDF performance
  - 50+ questions for good LSTM learning
  - Use natural language questions
  - Provide clear, concise answers

Example questions to include:
  ✓ Academic programs (BTech, MTech, etc.)
  ✓ Fee structure and scholarships
  ✓ Admission eligibility and process
  ✓ Campus facilities (hostel, library, etc.)
  ✓ Placement statistics
  ✓ Timings and calendar

───────────────────────────────────────────────────────

🔧 STEP 3: Train LSTM Model (Optional but Recommended)
────────────────────────────────────────
Command:
  python setup.py

What it does:
  ✓ Loads FAQ data
  ✓ Trains LSTM neural network
  ✓ Saves model files

Time: 1-2 minutes (depends on FAQ count)

Output:
  ✓ model/lstm_model.h5 (Neural network)
  ✓ model/lstm_tokenizer.pkl (Word indexer)
  ✓ model/lstm_encoder.pkl (Category encoder)

Note: If you skip this, TF-IDF still works but LSTM won't be available

───────────────────────────────────────────────────────

🚀 STEP 4: Launch the Bot
──────────────────────────
Command:
  streamlit run app.py

What happens:
  ✓ Web interface opens at http://localhost:8501
  ✓ You see two tabs: Chat and Admin Panel
  ✓ Bot is ready to answer questions!

Browser opens automatically.
If not, visit: http://localhost:8501

───────────────────────────────────────────────────────

💬 STEP 5: Use the Bot
──────────────────────
Tab 1: 🤖 Chat with Bot
  ✓ Type your question
  ✓ Click "Send"
  ✓ Bot responds with answer
  ✓ Shows confidence level
  ✓ Shows which model answered (TF-IDF or LSTM)

Tab 2: 🔧 Admin Panel
  ✓ See unanswered questions
  ✓ Provide answers
  ✓ Answers auto-added to FAQ
  ✓ Click "Retrain TF-IDF" or "Retrain LSTM"
  ✓ Bot learns and improves!

───────────────────────────────────────────────────────

🎯 How the Pipeline Works (Quick Version)
───────────────────────────────────────────

Your Question:
  "What is the BTech fee?"
        ↓
STEP 2: Clean & Lemmatize
  "fee b tech"  (normalized)
        ↓
STEP 3-4: TF-IDF + Similarity
  Find similar FAQ (90% match!)
  YES? → Return Answer ✅
        ↓
If NO, Try LSTM (Deep Learning)
  Understand semantic meaning
  High confidence? → Return Answer ✅
        ↓
If BOTH fail, Save for Learning
  Admin reviews next day
  Adds answer → Models retrain
  Bot learns! 🤖

───────────────────────────────────────────────────────

⚙️ Configuration (Optional)
─────────────────────────
File: utils/config.py

Key Settings:
  TFIDF_THRESHOLD = 0.45  (Lower = more lenient)
  LSTM_THRESHOLD = 0.60   (Lower = more lenient)
  LSTM_EPOCHS = 50        (More = better, slower)

Adjust if needed:
  ✓ Too many wrong answers? Raise thresholds
  ✓ Missing good answers? Lower thresholds
  ✓ LSTM too slow? Reduce LSTM_EPOCHS

───────────────────────────────────────────────────────

📊 Monitoring Performance
────────────────────────
Admin Panel → "Review Unanswered" tab shows:
  ✓ Questions bot couldn't answer
  ✓ Timestamp when asked
  ✓ You can answer them

Over time:
  ✓ Fewer unanswered questions
  ✓ Higher confidence scores
  ✓ Faster responses
  ✓ Better accuracy

───────────────────────────────────────────────────────

🆘 Troubleshooting
──────────────────

❌ "ModuleNotFoundError" when running app.py
   → Run: pip install -r requirements.txt

❌ "FileNotFoundError: data/faqs.csv"
   → Create data/faqs.csv with FAQ questions

❌ LSTM not working/model not loading
   → Run setup.py to train LSTM

❌ Slow response time
   → TF-IDF should be instant
   → LSTM takes 1-2 seconds
   → First LSTM call may be slower

❌ Bot not improving / answering same wrong
   → Retrain models from Admin Panel
   → Add more FAQ questions
   → Check threshold values

───────────────────────────────────────────────────────

📁 Project Structure
────────────────────
app.py                    ← MAIN FILE (Run this!)
setup.py                  ← Train LSTM (optional)
admin.py                  ← Legacy (redirects to app.py)

utils/
  └─ cleaner.py          ← Preprocessing + Lemmatization
  └─ config.py           ← Configuration

model/
  └─ nlp_engine.py       ← TF-IDF + LSTM pipeline
  └─ lstm_trainer.py     ← LSTM training
  └─ language_detect.py  ← Language detection

data/
  └─ faqs.csv            ← Your FAQ database
  └─ unanswered.csv      ← Questions bot couldn't answer

───────────────────────────────────────────────────────

📚 Key Files to Understand
──────────────────────────
1. app.py
   - Main chatbot interface
   - Admin panel
   - Both integrated

2. utils/cleaner.py
   - STEP 2 of pipeline
   - Text preprocessing

3. model/nlp_engine.py
   - STEP 3-7 of pipeline
   - TF-IDF + LSTM

4. model/lstm_trainer.py
   - Train LSTM model
   - Save for later use

5. README.md & PIPELINE_EXPLANATION.md
   - Full technical documentation
   - Perfect for viva/report

───────────────────────────────────────────────────────

🎓 For Your Viva/Report
────────────────────
Read these files:
  1. README.md - System overview
  2. PIPELINE_EXPLANATION.md - 8-step detailed explanation
  3. app.py - Implementation code

Key points to explain:
  ✓ Hybrid NLP approach (TF-IDF + LSTM)
  ✓ Preprocessing & Lemmatization
  ✓ TF-IDF for fast matching
  ✓ LSTM for semantic understanding
  ✓ Self-learning loop
  ✓ Real-time admin panel

───────────────────────────────────────────────────────

🚀 Next Steps After Installation
────────────────────────────────
1. Add FAQs to data/faqs.csv (50+ for best results)
2. Run: python setup.py (trains LSTM)
3. Run: streamlit run app.py (launches bot)
4. Test in browser - should work instantly!
5. Use Admin Panel to add more questions

───────────────────────────────────────────────────────

💡 Pro Tips
──────────
✓ Start with 20 FAQs, expand gradually
✓ Keep questions and answers clear and concise
✓ Retrain LSTM after adding 10+ new questions
✓ Use Admin Panel to monitor unanswered questions
✓ Adjust thresholds based on your accuracy needs

───────────────────────────────────────────────────────

Questions? Check:
  📖 README.md - Full documentation
  📖 PIPELINE_EXPLANATION.md - Technical details
  💻 Code comments in Python files

Happy Chatting! 🤖✨

═══════════════════════════════════════════════════════
""")

# Quick validation
import os
import sys

print("\n✅ Quick System Check:\n")

files_to_check = [
    "app.py",
    "setup.py",
    "requirements.txt",
    "README.md",
    "PIPELINE_EXPLANATION.md",
    "utils/cleaner.py",
    "utils/config.py",
    "model/nlp_engine.py",
    "model/lstm_trainer.py",
    "data/faqs.csv"
]

missing = []
for file in files_to_check:
    if os.path.exists(file):
        print(f"  ✓ {file}")
    else:
        print(f"  ✗ {file} (Create this!)")
        missing.append(file)

if not missing:
    print("\n✅ All files present! You're ready to go!")
else:
    print(f"\n⚠ Missing files: {', '.join(missing)}")
    if "data/faqs.csv" in missing:
        print("\n💡 Create data/faqs.csv with your FAQ questions!")
        print("   Format: question, answer, category")
