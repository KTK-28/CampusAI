import pandas as pd
import numpy as np
import joblib
import os
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from utils.cleaner import TextPreprocessor


class TFIDFEngine:
    """
    STEP 3 & 4: TF-IDF Vectorization + Cosine Similarity Matching
    
    This is the FAST, Traditional NLP approach that handles known questions
    """
    
    def __init__(self, faq_path):
        self.df = pd.read_csv(faq_path)
        self.preprocessor = TextPreprocessor()
        
        # Preprocess all FAQ questions
        cleaned_questions = self.preprocessor.clean_batch(self.df['question'].tolist())
        
        # TF-IDF Vectorization
        self.vectorizer = TfidfVectorizer(
            stop_words='english',
            ngram_range=(1, 2),
            max_features=500
        )
        self.X = self.vectorizer.fit_transform(cleaned_questions)
        self.cleaned_questions = cleaned_questions
    
    def find_similar(self, query, threshold=0.45):
        """
        STEP 3-4: TF-IDF + Cosine Similarity
        
        Args:
            query (str): User question (will be cleaned)
            threshold (float): Minimum similarity score (0-1)
            
        Returns:
            tuple: (question, answer, category, confidence_score)
                   or (None, None, None, 0.0) if below threshold
        """
        # Clean the query
        cleaned_query = self.preprocessor.clean_text(query)
        
        # Vectorize query
        q_vec = self.vectorizer.transform([cleaned_query])
        
        # Calculate cosine similarity with all FAQs
        similarities = cosine_similarity(q_vec, self.X)[0]
        
        # Find best match
        best_idx = similarities.argmax()
        best_score = similarities[best_idx]
        
        # STEP 5: Similarity Threshold Check
        if best_score >= threshold:
            row = self.df.iloc[best_idx]
            return {
                'matched_question': row['question'],
                'answer': row['answer'],
                'category': row['category'],
                'confidence': float(best_score),
                'method': 'TF-IDF'
            }
        
        return {
            'matched_question': None,
            'answer': None,
            'category': None,
            'confidence': float(best_score),
            'method': 'TF-IDF'
        }


class NLPModel:
    """
    MAIN HYBRID NLP SYSTEM
    Combines TF-IDF + LSTM for robust question answering
    """
    
    def __init__(self, faq_path, lstm_model_path=None):
        self.faq_path = faq_path
        self.df = pd.read_csv(faq_path)
        self.preprocessor = TextPreprocessor()
        
        # Initialize TF-IDF Engine
        self.tfidf_engine = TFIDFEngine(faq_path)
        
        # Initialize LSTM (will be loaded if available)
        self.lstm_model = None
        self.lstm_model_path = lstm_model_path or "model/lstm_model.h5"
        self.lstm_tokenizer_path = "model/lstm_tokenizer.pkl"
        self.load_lstm_model()
    
    def load_lstm_model(self):
        """Load pre-trained LSTM model if it exists"""
        try:
            if os.path.exists(self.lstm_model_path):
                from tensorflow.keras.models import load_model
                self.lstm_model = load_model(self.lstm_model_path)
                self.lstm_tokenizer = joblib.load(self.lstm_tokenizer_path)
                print("✓ LSTM Model loaded successfully")
        except Exception as e:
            print(f"⚠ LSTM Model not available yet: {e}")
            self.lstm_model = None
    
    def find(self, query, tfidf_threshold=0.45, lstm_threshold=0.60):
        """
        COMPLETE HYBRID PIPELINE
        
        STEP 1: User asks question → enters preprocessing
        STEP 2: Text is preprocessed + lemmatized
        STEP 3-4: TF-IDF + Cosine similarity attempts match
        STEP 5: Check threshold
        STEP 6-7: If TF-IDF fails, LSTM takes over for semantic understanding
        STEP 8: If both fail, question is saved for learning
        
        Args:
            query (str): User question
            tfidf_threshold (float): TF-IDF confidence threshold
            lstm_threshold (float): LSTM confidence threshold
            
        Returns:
            dict: Complete response with answer, source, confidence, etc.
        """
        
        # STEP 1-2: Preprocessing happens inside engines
        
        # STEP 3-5: Try TF-IDF First (FAST)
        tfidf_result = self.tfidf_engine.find_similar(query, tfidf_threshold)
        
        if tfidf_result['answer'] is not None:
            # TF-IDF found a good match!
            return tfidf_result
        
        # STEP 6-7: TF-IDF Failed → Try LSTM (DEEP LEARNING)
        if self.lstm_model is not None:
            lstm_result = self._lstm_predict(query, lstm_threshold)
            if lstm_result['answer'] is not None:
                return lstm_result
        
        # STEP 8: Both failed → Mark for learning
        return {
            'matched_question': None,
            'answer': None,
            'category': None,
            'confidence': 0.0,
            'method': 'NONE - Question saved for learning'
        }
    
    def _lstm_predict(self, query, threshold):
        """
        Use LSTM for semantic understanding when TF-IDF fails
        
        LSTM learns:
        - Sentence patterns
        - Semantic structure
        - Long-term word dependencies
        
        So "Tell me BTech fees structure" maps to the right answer
        even if it's phrased differently than training questions.
        """
        try:
            from tensorflow.keras.preprocessing.sequence import pad_sequences
            
            cleaned_query = self.preprocessor.clean_text(query)
            sequence = self.lstm_tokenizer.texts_to_sequences([cleaned_query])
            padded = pad_sequences(sequence, maxlen=20)
            
            # Get prediction probabilities
            predictions = self.lstm_model.predict(padded, verbose=0)[0]
            best_idx = np.argmax(predictions)
            confidence = float(predictions[best_idx])
            
            if confidence >= threshold:
                row = self.df.iloc[best_idx]
                return {
                    'matched_question': row['question'],
                    'answer': row['answer'],
                    'category': row['category'],
                    'confidence': confidence,
                    'method': 'LSTM (Deep Learning)'
                }
            
            return {
                'matched_question': None,
                'answer': None,
                'category': None,
                'confidence': confidence,
                'method': 'LSTM (Deep Learning)'
            }
        
        except Exception as e:
            print(f"LSTM Error: {e}")
            return {
                'matched_question': None,
                'answer': None,
                'category': None,
                'confidence': 0.0,
                'method': 'LSTM (Deep Learning)'
            }
