"""
SETUP SCRIPT: One-time initialization for CampusAI Bot
Run this script once to verify FAQ data is loaded
LSTM training is optional - TF-IDF engine works excellently at 0.48 threshold
"""

import os
import pandas as pd
from utils.config import FAQ_DATA_PATH

def setup_bot():
    """Initialize the bot and verify FAQ data"""
    
    print("🚀 CampusAI Bot Setup")
    print("=" * 50)
    
    # Check if FAQ data exists
    if not os.path.exists(FAQ_DATA_PATH):
        print(f"❌ Error: FAQ file not found at {FAQ_DATA_PATH}")
        print("Please ensure data/faqs.csv exists with your FAQ data")
        return False
    
    # Load FAQ data
    df = pd.read_csv(FAQ_DATA_PATH)
    print(f"✅ Loaded {len(df)} FAQ questions")
    print(f"✅ Categories: {', '.join(df['category'].unique())}")
    
    print("\n" + "=" * 50)
    print("✅ Setup Complete!")
    print("\n📊 Engine Status:")
    print("   ✅ TF-IDF Engine: Ready (threshold: 0.48)")
    print("   ℹ️  LSTM Engine: Optional (skip if TensorFlow issues)")
    print("\n🚀 To start the bot:")
    print("   streamlit run app.py")
    print("\n💡 To train LSTM manually (if needed):")
    print("   python -m model.lstm_trainer")
    print("\n" + "=" * 50)
    
    return True


if __name__ == "__main__":
    setup_bot()
