"""
Text Preprocessing & Lemmatization Module
Handles: Lowercasing, Punctuation Removal, Stopwords, Lemmatization
"""

import re
import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

# Download required NLTK data
try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')

try:
    nltk.data.find('corpora/wordnet')
except LookupError:
    nltk.download('wordnet')

try:
    nltk.data.find('corpora/averaged_perceptron_tagger')
except LookupError:
    nltk.download('averaged_perceptron_tagger')


class TextPreprocessor:
    """Preprocesses and lemmatizes text for NLP models"""
    
    def __init__(self):
        self.lemmatizer = WordNetLemmatizer()
        self.stop_words = set(stopwords.words('english'))
    
    def clean_text(self, text):
        """
        STEP 2 in Pipeline: Preprocessing + Lemmatization
        
        Process:
        1. Convert to lowercase
        2. Remove punctuation
        3. Remove stopwords
        4. Lemmatization
        
        Args:
            text (str): Raw user input
            
        Returns:
            str: Cleaned and lemmatized text
        """
        # Step 1: Lowercase
        text = text.lower()
        
        # Step 2: Remove punctuation and extra whitespace
        text = re.sub(r'[^\w\s]', '', text)
        text = re.sub(r'\s+', ' ', text).strip()
        
        # Step 3: Tokenize and remove stopwords
        tokens = text.split()
        tokens = [word for word in tokens if word not in self.stop_words]
        
        # Step 4: Lemmatization (fees → fee, studying → study)
        tokens = [self.lemmatizer.lemmatize(word) for word in tokens]
        
        return ' '.join(tokens)
    
    def clean_batch(self, texts):
        """
        Preprocess multiple texts at once
        
        Args:
            texts (list): List of text strings
            
        Returns:
            list: List of cleaned texts
        """
        return [self.clean_text(text) for text in texts]


# Example usage:
if __name__ == "__main__":
    preprocessor = TextPreprocessor()
    
    examples = [
        "What are the fees for B.Tech?",
        "Tell me about university's studying programs",
        "How much do universities charge?"
    ]
    
    for text in examples:
        cleaned = preprocessor.clean_text(text)
        print(f"Original: {text}")
        print(f"Cleaned:  {cleaned}\n")
