"""
Configuration Settings for CampusAI Bot
"""

# ==================== PATHS ====================
FAQ_DATA_PATH = "data/faqs.csv"
UNANSWERED_PATH = "data/unanswered.csv"
LSTM_MODEL_PATH = "model/lstm_model.h5"
LSTM_TOKENIZER_PATH = "model/lstm_tokenizer.pkl"
LSTM_ENCODER_PATH = "model/lstm_encoder.pkl"

# ==================== THRESHOLDS ====================
# TF-IDF Threshold: If similarity < threshold, try LSTM
TFIDF_THRESHOLD = 0.48  # 0-1 scale (48% - catches all keyword-based questions like "What about placements?")

# LSTM Threshold: If confidence < threshold, mark as unanswered
LSTM_THRESHOLD = 0.65   # 0-1 scale (65% - LSTM will handle edge cases when trained)

# ==================== MODEL PARAMETERS ====================
# TF-IDF
TFIDF_MAX_FEATURES = 500
TFIDF_NGRAM_RANGE = (1, 2)

# LSTM
LSTM_EMBEDDING_DIM = 128
LSTM_UNITS = 64
LSTM_MAX_SEQUENCE_LENGTH = 20
LSTM_EPOCHS = 50
LSTM_BATCH_SIZE = 16

# ==================== STOPWORDS & PREPROCESSING ====================
LANGUAGE = 'english'
REMOVE_STOPWORDS = True
USE_LEMMATIZATION = True

# ==================== FAQ CATEGORIES ====================
FAQ_CATEGORIES = [
    "Academics",
    "Fees",
    "Admissions",
    "Hostel",
    "Campus",
    "Placements",
    "Facilities",
    "Other"
]

# ==================== SYSTEM PROMPTS ====================
ANSWER_FOUND_MSG = "✅ I found the answer to your question!"
ANSWER_NOT_FOUND_MSG = "🤔 I don't know this yet, but I've saved your question for learning!"
MODEL_TRAINING_MSG = "📚 Models will be retrained with new data soon."

print("✅ Configuration loaded successfully!")
