"""
LSTM Deep Learning Model for Semantic Question Understanding
STEP 6-7: LSTM learns semantic structure and long-term word dependencies

The LSTM is trained to map:
Questions → Answer Categories

It learns patterns like:
- "fees" / "fee" / "cost" / "tuition" / "charges" are similar
- These words appear with "BTech" / "Btech" / "engineering"
- Context: "BTech structure fees" → maps to answer about BTech fees

Unlike TF-IDF which is keyword-based, LSTM understands semantic meaning.
"""

import numpy as np
import pandas as pd
import joblib
import os
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Embedding, LSTM, Dense, Dropout
from tensorflow.keras.preprocessing.text import Tokenizer
from tensorflow.keras.preprocessing.sequence import pad_sequences
from sklearn.preprocessing import LabelEncoder
from utils.cleaner import TextPreprocessor


class LSTMTrainer:
    """
    Trains LSTM model on FAQ data for semantic question understanding
    """
    
    def __init__(self, faq_path, model_save_path="model/lstm_model.h5"):
        self.faq_path = faq_path
        self.model_save_path = model_save_path
        self.tokenizer_path = "model/lstm_tokenizer.pkl"
        self.preprocessor = TextPreprocessor()

        self.model = None
        self.tokenizer = None
        self.max_sequence_length = 20
        self.embedding_dim = 128
        self.lstm_units = 64
    
    def prepare_data(self, df):
        """
        Prepare data for LSTM training

        X: Questions (sequences of word indices)
        y: Answer indices (labels)
        """
        # Clean all questions
        cleaned_questions = [
            self.preprocessor.clean_text(q)
            for q in df['question'].tolist()
        ]

        # Tokenize questions
        self.tokenizer = Tokenizer(num_words=1000, oov_token="<OOV>")
        self.tokenizer.fit_on_texts(cleaned_questions)

        X_sequences = self.tokenizer.texts_to_sequences(cleaned_questions)
        X = pad_sequences(
            X_sequences,
            maxlen=self.max_sequence_length,
            padding='post'
        )

        # Predict answer index
        y = np.arange(len(df))

        return X, y
    
    def build_model(self, num_classes):
        """
        Build LSTM Neural Network
        
        Architecture:
        - Embedding Layer: Convert word indices to dense vectors
        - LSTM Layer: Learn long-term dependencies (fees vs studying patterns)
        - Dropout: Prevent overfitting
        - Dense Layer: Output probabilities for each answer category
        """
        self.model = Sequential([
            Embedding(
                input_dim=1000,
                output_dim=self.embedding_dim,
                input_length=self.max_sequence_length
            ),
            LSTM(self.lstm_units, return_sequences=False),
            Dropout(0.2),
            Dense(32, activation='relu'),
            Dropout(0.2),
            Dense(num_classes, activation='softmax')  # Output layer
        ])
        
        self.model.compile(
            optimizer='adam',
            loss='sparse_categorical_crossentropy',
            metrics=['accuracy']
        )
        
        return self.model
    
    def train(self, df, epochs=50, batch_size=16, validation_split=0.2):
        """
        Train the LSTM model
        
        Args:
            df: FAQ dataframe with 'question', 'answer', 'category'
            epochs: Number of training iterations
            batch_size: Samples per batch
            validation_split: % of data for validation
        """
        print("📊 Preparing data for LSTM training...")
        X, y = self.prepare_data(df)

        num_classes = len(df)

        print("🏗 Building LSTM model...")
        self.build_model(num_classes)
        
        num_classes = len(df)
        print(f"🎓 Training LSTM... (epochs: {epochs}, batch_size: {batch_size}, num_classes: {num_classes})")
        history = self.model.fit(
            X, y,
            epochs=epochs,
            batch_size=batch_size,
            validation_split=validation_split,
            verbose=1
        )

        return history
    
    def save_model(self):
        """Save trained model and tokenizer"""
        os.makedirs("model", exist_ok=True)

        self.model.save(self.model_save_path)
        joblib.dump(self.tokenizer, self.tokenizer_path)

        print(f"✅ Model saved to {self.model_save_path}")
        print(f"✅ Tokenizer saved to {self.tokenizer_path}")
    
    def load_model(self):
        """Load saved model and tokenizer"""
        from tensorflow.keras.models import load_model

        if os.path.exists(self.model_save_path):
            self.model = load_model(self.model_save_path)
            self.tokenizer = joblib.load(self.tokenizer_path)
            print("✅ Model loaded successfully")
            return True
        return False


# Training Script - Run this once to train the model
if __name__ == "__main__":
    trainer = LSTMTrainer("data/faqs.csv")
    
    df = pd.read_csv("data/faqs.csv")
    print(f"📚 Training on {len(df)} FAQ questions\n")
    
    history = trainer.train(df, epochs=50)
    trainer.save_model()
    
    print("\n✅ LSTM Training Complete!")
