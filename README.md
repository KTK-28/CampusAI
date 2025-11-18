# 🎓 CampusAI Bot - Hybrid NLP System

**A Smart Campus Chatbot using TF-IDF + Cosine Similarity + Lemmatization + LSTM Deep Learning**

## 📚 System Architecture

Your chatbot uses a **Hybrid NLP Pipeline** combining Traditional and Deep Learning approaches:

```
┌────────────────────┐
│ User Question      │
└─────────┬──────────┘
          │
          ▼
┌────────────────────────┐
│ STEP 2: Preprocessing  │
│ + Lemmatization        │
│ (cleaner.py)           │
└─────────┬──────────────┘
          │
          ▼
┌─────────────────────────────────────────┐
│ STEP 3-5: TF-IDF + Cosine Similarity    │
│ (nlp_engine.py - TFIDFEngine class)     │
│ If similarity ≥ 0.45 threshold:         │
│ ✔ Return FAQ Answer                     │
└─────────┬───────────────────────────────┘
          │ If score < threshold
          ▼
┌─────────────────────────────────────────┐
│ STEP 6-7: LSTM Deep Learning Model      │
│ (lstm_trainer.py - Semantic Understanding)
│ Learn sentence patterns & dependencies  │
│ If confidence ≥ 0.60 threshold:         │
│ ✔ Return LSTM Predicted Answer          │
└─────────┬───────────────────────────────┘
          │ If both fail
          ▼
┌─────────────────────────────────────────┐
│ STEP 8: Save for Learning               │
│ Question → unanswered.csv               │
│ Admin reviews → Adds to FAQ             │
│ Models retrain → Bot learns!            │
└─────────────────────────────────────────┘
```

---

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the Chatbot

```bash
streamlit run app.py
```

### 3. Navigate Using Sidebar

- **🤖 Chat with Bot**: Ask questions
- **🔧 Admin Panel**: Manage FAQ database & retrain models

---

## 📊 How Each Component Works

### STEP 1: User Asks a Question
```
Example: "What is the fee of B.Tech at JIET?"
```

### STEP 2: Preprocessing + Lemmatization (`cleaner.py`)
```
Input:  "What are the fees for B.Tech?"

Processing:
✔ Lowercase:     "what are the fees for b.tech?"
✔ Remove punct:  "what are the fees for b tech"
✔ Remove stop:   "fees b tech"
✔ Lemmatize:     "fee b tech"  (fees → fee)

Output: "fee b tech"
```

**Why Lemmatization?** It normalizes words:
- `fees`, `fee`, `costs`, `charges` → all understood as similar
- `studying`, `study`, `studies` → all understood as similar

### STEP 3-4: TF-IDF + Cosine Similarity (`nlp_engine.py`)

**TF-IDF (Term Frequency - Inverse Document Frequency):**
- Converts text into numerical vectors
- Considers word importance in the dataset
- Fast keyword-based matching

**Cosine Similarity:**
- Measures angle between vectors (0-1 scale)
- 1.0 = perfect match, 0.0 = no relation

```python
Similarity Score = cosine_similarity(user_question_vector, FAQ_questions_vectors)

Result for each FAQ:
  Q1: 0.92 ✅ (MATCH!)
  Q2: 0.34
  Q3: 0.18
```

### STEP 5: Threshold Check

```
if similarity_score >= 0.45:
    ✔ Return answer  (TF-IDF found it!)
else:
    → Move to LSTM  (TF-IDF failed, try deep learning)
```

### STEP 6-7: LSTM Model (`lstm_trainer.py`)

**When TF-IDF Fails**, LSTM takes over for **Semantic Understanding**:

**LSTM learns:**
- Sentence patterns and structure
- Long-term word dependencies
- Question → Answer relationships

**Example - Variations LSTM Understands:**
- "Tell me BTech fee structure"
- "What's the cost of engineering?"
- "How much for BTech program?"

All map to the same answer despite different phrasing!

**LSTM Architecture:**
```
Input (Question) 
    ↓
Embedding Layer (word vectors)
    ↓
LSTM Layer (learns dependencies)
    ↓
Dropout Layer (prevent overfitting)
    ↓
Dense Layers
    ↓
Output (Probability for each answer category)
```

### STEP 8: Self-Learning Loop

If both TF-IDF & LSTM fail:
1. ❓ Question saved to `unanswered.csv`
2. 👨‍💼 Admin reviews in **Admin Panel**
3. 💬 Admin provides answer
4. ✅ Added to FAQ database automatically
5. 🔄 Both models retrained
6. 🤖 Bot becomes smarter!

---

## 🔧 Admin Panel Features

### 1. Review Unanswered Questions
- See all questions the bot couldn't answer
- Provide answers
- Automatically adds to FAQ database

### 2. View FAQ Database
- See all questions and answers
- Download backup (CSV)
- Edit as needed

### 3. Retrain Models

**Option A: Retrain TF-IDF (⚡ Fast - 1 second)**
```python
# Best for small updates (1-5 new questions)
Click "Retrain TF-IDF" button
```

**Option B: Retrain LSTM (🚀 Slow - 1-2 minutes)**
```python
# Best for many updates (10+ new questions)
# Model learns semantic patterns from all questions
Click "Retrain LSTM" button
```

---

## 📁 Project Structure

```
BotAi/
├── app.py                      # Main Streamlit app (Chat + Admin)
├── admin.py                    # Legacy (redirects to app.py)
├── requirements.txt            # Dependencies
│
├── utils/
│   ├── cleaner.py             # Preprocessing + Lemmatization
│   └── config.py              # Configuration & Thresholds
│
├── model/
│   ├── nlp_engine.py          # TF-IDF + LSTM Pipeline
│   ├── lstm_trainer.py        # LSTM Training Script
│   ├── language_detect.py     # Language detection
│   ├── lstm_model.h5          # Trained LSTM (generated)
│   ├── lstm_tokenizer.pkl     # LSTM tokenizer (generated)
│   └── __pycache__/
│
└── data/
    ├── faqs.csv               # FAQ Database
    └── unanswered.csv         # Unanswered questions (for learning)
```

---

## 🎓 Training LSTM Model (First Time Setup)

If you want to train LSTM separately:

```bash
python model/lstm_trainer.py
```

This will:
1. Load all FAQ questions
2. Preprocess & lemmatize them
3. Build & train LSTM neural network
4. Save model files to `model/` directory

---

## ⚙️ Configuration (`utils/config.py`)

Adjust these thresholds based on your needs:

```python
TFIDF_THRESHOLD = 0.45   # Lower = more lenient, Higher = more strict
LSTM_THRESHOLD = 0.60    # Lower = more lenient, Higher = more strict

LSTM_EPOCHS = 50         # More = better but slower
LSTM_BATCH_SIZE = 16     # Training batch size
```

---

## 📊 Example FAQ CSV Format

```csv
question,answer,category
"What are the fees for B.Tech?","B.Tech fees are ₹2,00,000 per year. Scholarships available.","Fees"
"What is the admission process?","Apply online, submit documents, attend interview.","Admissions"
"Do you have hostel facilities?","Yes, separate hostels for boys and girls.","Hostel"
```

---

## 🔄 Data Flow

```
User Input
    ↓
[app.py]
    ↓
[Preprocessing - cleaner.py]
    ↓
[TF-IDF Engine - nlp_engine.py]
    ├─ Score ≥ 0.45? → Return Answer ✅
    └─ Score < 0.45? → Try LSTM
           ↓
       [LSTM Model - lstm_trainer.py]
       ├─ Confidence ≥ 0.60? → Return Answer ✅
       └─ Confidence < 0.60? → Mark Unanswered
              ↓
       [Admin Reviews - app.py Admin Panel]
       ├─ Adds to FAQ
       └─ Retrain Models
```

---

## 💡 Tips for Best Results

1. **Start with at least 20-30 FAQ questions** for good TF-IDF performance
2. **For LSTM training**: Use 50+ questions for better semantic learning
3. **Regularly retrain LSTM** after adding 10+ new questions
4. **Use clear, varied question phrasings** in FAQ database
5. **Monitor confidence scores** - adjust thresholds if needed

---

## 🚀 Next Steps

1. **Populate FAQ Database**: Add your college's FAQs to `data/faqs.csv`
2. **Train LSTM**: Run `python model/lstm_trainer.py`
3. **Launch Bot**: Run `streamlit run app.py`
4. **Admin Panel**: Review questions and retrain as needed
5. **Continuous Learning**: Keep adding answered questions to improve the bot

---

## 📚 Project Report Structure

**For Your Viva/Report, explain this flow:**

1. **Problem**: Chatbot needs to answer diverse questions from students
2. **Solution**: Hybrid NLP Pipeline
3. **Step 1**: User asks question
4. **Step 2**: Preprocessing + Lemmatization (normalize text)
5. **Step 3-4**: TF-IDF vectorization + Cosine similarity (fast matching)
6. **Step 5**: Threshold check (quality control)
7. **Step 6-7**: LSTM fallback (semantic understanding)
8. **Step 8**: Self-learning (continuous improvement)

---

## 🎯 Key Advantages

| Feature | Benefit |
|---------|---------|
| **TF-IDF** | Fast, accurate for exact/similar questions |
| **LSTM** | Understands variations in question phrasing |
| **Lemmatization** | Normalizes different word forms |
| **Hybrid** | Combines speed of TF-IDF with intelligence of LSTM |
| **Self-Learning** | Bot improves as admins add answers |
| **Thresholds** | Quality control - don't guess when unsure |

---

**Happy Chatting! 🤖✨**
