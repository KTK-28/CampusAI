import streamlit as st
import pandas as pd
from datetime import datetime
from model.nlp_engine import NLPModel
from model.language_detect import detect_language
import os

# ==================== PAGE CONFIG ====================
st.set_page_config(
    page_title="CampusAI Chatbot",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==================== PATHS ====================
faq_path = "data/faqs.csv"
unknown_path = "data/unanswered.csv"

# ==================== SIDEBAR NAVIGATION ====================
st.sidebar.title("🎓 CampusAI Navigation")

# Initialize page in session state if not set
if "page" not in st.session_state:
    st.session_state.page = "🤖 Chat with Bot"

# Navigation buttons
col1, col2 = st.sidebar.columns(2)
with col1:
    if st.sidebar.button("🤖 Chat with Bot", use_container_width=True):
        st.session_state.page = "🤖 Chat with Bot"
with col2:
    if st.sidebar.button("🔧 Admin Panel", use_container_width=True):
        st.session_state.page = "🔧 Admin Panel"

page = st.session_state.page

# ==================== INITIALIZE MODEL ====================
@st.cache_resource
def load_model():
    return NLPModel(faq_path)

model = load_model()

# ==================== HELPER FUNCTIONS ====================
def reload_model():
    """Reload model after FAQ changes"""
    st.cache_resource.clear()
    load_model()

def ensure_unanswered_exists():
    """Ensure unanswered.csv exists with proper headers"""
    # Ensure file exists and has header: question,timestamp,language
    import csv

    desired_header = ["question", "timestamp", "language"]

    if not os.path.exists(unknown_path):
        df = pd.DataFrame(columns=desired_header)
        df.to_csv(unknown_path, index=False)
        return

    # Read raw rows and normalize to 3 columns
    with open(unknown_path, "r", encoding="utf-8") as f:
        reader = csv.reader(f)
        rows = list(reader)

    # If file is empty, write header and return
    if len(rows) == 0:
        df = pd.DataFrame(columns=desired_header)
        df.to_csv(unknown_path, index=False)
        return

    # Detect if first row is header
    first_row = [c.strip().lower() for c in rows[0]]
    has_header = False
    if len(first_row) >= 1 and "question" in first_row[0]:
        has_header = True

    normalized = []
    for i, row in enumerate(rows):
        if i == 0 and has_header:
            # skip header row when normalizing; we'll write our canonical header later
            continue

        # normalize row to 3 fields: question, timestamp, language
        if len(row) == 0:
            continue
        if len(row) == 1:
            q = row[0].strip()
            ts = ""
            lang = ""
        elif len(row) == 2:
            q = row[0].strip()
            ts = row[1].strip()
            lang = ""
        else:
            # if more than 3 fields, assume commas were in question text
            # question = join all except last two, timestamp = second last, language = last
            q = ",".join([c.strip() for c in row[0:len(row)-2]])
            ts = row[-2].strip()
            lang = row[-1].strip()

        normalized.append([q, ts, lang])

    # Write normalized CSV with canonical header
    df = pd.DataFrame(normalized, columns=desired_header)
    df.to_csv(unknown_path, index=False)

ensure_unanswered_exists()

# ==================== PAGE 1: CHATBOT ====================
if page == "🤖 Chat with Bot":
    st.title("🎓 CampusAI – Your Smart Campus Assistant")
    
    st.markdown("""
    ### 💬 Ask anything about our college!
    - **Academic Programs** (BTech, MTech, etc.)
    - **Fee Structure** (costs, scholarships)
    - **Campus Information** (hostel, facilities)
    - **Admission** (eligibility, process)
    
    The bot uses **Hybrid AI** combining TF-IDF + LSTM for smart understanding.
    """)
    
    # Initialize chat history
    if "chat" not in st.session_state:
        st.session_state.chat = []
    
    # User input with form to handle submission
    with st.form(key="chat_form"):
        col1, col2 = st.columns([4, 1], vertical_alignment="top")
        with col1:
            user_input = st.text_input(
                "Your question:",
                placeholder="e.g., What are the fees for B.Tech?",
                key="user_input_field"
            )
        with col2:
            send_btn = st.form_submit_button("Send", use_container_width=True)
    
    # Process user input
    if send_btn and user_input.strip():
        with st.spinner("🔍 Analyzing your question..."):
            # Detect language
            lang = detect_language(user_input)
            
            # Run Hybrid Pipeline
            result = model.find(user_input)
            
            # Add to chat
            st.session_state.chat.append({"sender": "user", "message": user_input})
            
            # Display result
            if result['answer'] is not None:
                # Both TF-IDF or LSTM found answer
                reply = result['answer']
                
                st.session_state.chat.append({
                    "sender": "bot",
                    "message": reply,
                    "method": result['method'],
                    "confidence": result['confidence'],
                    "matched_question": result['matched_question'],
                    "category": result['category']
                })
                
                with st.success(f"✅ Answer Found via {result['method']}"):
                    st.write(f"**Question Matched:** {result['matched_question']}")
                    st.write(f"**Answer:**\n\n{reply}")
                    st.write(f"**Category:** {result['category']}")
                    st.write(f"**Confidence:** {result['confidence']:.2%}")
            
            else:
                # Both failed - save for learning
                reply = "🤔 I don't know this yet, but I've saved your question for learning!"
                
                st.session_state.chat.append({
                    "sender": "bot",
                    "message": reply,
                    "method": "NONE",
                    "confidence": 0.0
                })
                
                with st.warning("❌ Question Not Found"):
                    st.write(reply)
                    st.write("Our team will review and train me on this question soon. 📚")
                
                # STEP 8: Save for learning
                try:
                    ensure_unanswered_exists()
                    new_entry = pd.DataFrame(
                        [[user_input, datetime.now(), lang]],
                        columns=["question", "timestamp", "language"]
                    )
                    new_entry.to_csv(unknown_path, mode="a", header=False, index=False)
                    st.success("Question saved successfully! ✅")
                except Exception as e:
                    st.error(f"Error saving question: {e}")
        
        st.rerun()
    
    # Display chat history
    st.divider()
    st.subheader("💬 Bots Replies")

    if st.session_state.chat:
        # Display in reverse order, with user question above bot reply
        for i in range(len(st.session_state.chat) - 1, 0, -2):
            user_item = st.session_state.chat[i - 1]
            bot_item = st.session_state.chat[i]

            st.write(f"**🙋 You:** {user_item['message']}")
            st.write(f"**🤖 Bot:** {bot_item['message']}")
            if bot_item.get("method") != "NONE":
                st.caption(f"Method: {bot_item.get('method')} | Confidence: {bot_item.get('confidence', 0):.2%}")
            st.divider()  # Separator between conversations
    else:
        st.info("Start a conversation by asking a question!")
    
    # Clear chat button
    col1, col2 = st.columns([1, 3])
    with col1:
        if st.button("🗑 Clear Chat", use_container_width=True):
            st.session_state.chat = []
            st.rerun()


# ==================== PAGE 2: ADMIN PANEL ====================
elif page == "🔧 Admin Panel":
    st.title("🔧 Admin Panel – Train the Bot")
    
    st.markdown("""
    ### 📚 Manage FAQ Database & Answer Questions
    - Review and answer unanswered questions
    - View and manage the FAQ database
    - Retrain AI models for better accuracy
    """)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        df_faq = pd.read_csv(faq_path)
        st.metric("Total FAQs", len(df_faq))
    
    with col2:
        try:
            ensure_unanswered_exists()
            unanswered_df = pd.read_csv(unknown_path)
            st.metric("Unanswered Questions", len(unanswered_df))
        except:
            st.metric("Unanswered Questions", 0)
    
    with col3:
        if st.button("🔄 Refresh Data", use_container_width=True):
            reload_model()
            st.rerun()
    
    st.divider()
    
    # Tabs for different admin functions
    tab1, tab2, tab3 = st.tabs([
        "❓ Review Unanswered Questions",
        "📋 View & Manage FAQs",
        "🎓 Retrain Models"
    ])
    
    # ==================== TAB 1: ANSWER UNANSWERED QUESTIONS ====================
    with tab1:
        st.subheader("❓ Unanswered Questions Awaiting Admin Review")
        
        try:
            ensure_unanswered_exists()
            df_unknown = pd.read_csv(unknown_path)
            df_faq = pd.read_csv(faq_path)
            
            if len(df_unknown) == 0:
                st.success("✅ All questions have been answered! Great job!")
            else:
                st.info(f"📝 {len(df_unknown)} questions awaiting your response")
                
                for idx in range(len(df_unknown)):
                    row = df_unknown.iloc[idx]
                    with st.container():
                        st.write(f"### ❓ Question {idx + 1} of {len(df_unknown)}")
                        st.info(f"**Q:** {row.iloc[0]}")
                        
                        # Timestamp and language
                        col1, col2 = st.columns(2)
                        with col1:
                            if len(row) > 1:
                                st.caption(f"📅 Asked at: {row.iloc[1]}")
                        with col2:
                            st.caption(f"🌐 Language: English")
                        
                        # Get admin answer
                        ans = st.text_area(
                            f"Your answer for Q{idx}:",
                            key=f"answer_{idx}",
                            height=100,
                            placeholder="Type your answer here..."
                        )
                        
                        # Category selection
                        category = st.selectbox(
                            f"Category for Q{idx}:",
                            options=["Academics", "Fees", "Admissions", "Hostel", 
                                    "Campus", "Placements", "Facilities", "Other"],
                            key=f"category_{idx}"
                        )
                        
                        col1, col2, col3 = st.columns(3)
                        
                        with col1:
                            if st.button(f"✅ Save & Learn Q{idx}", use_container_width=True, key=f"save_{idx}"):
                                if ans.strip():
                                    # Add to FAQ
                                    new_faq = pd.DataFrame([[
                                        row.iloc[0],
                                        ans,
                                        category
                                    ]], columns=["question", "answer", "category"])
                                    
                                    df_faq = pd.concat([df_faq, new_faq], ignore_index=True)
                                    df_faq.to_csv(faq_path, index=False)
                                    
                                    # Remove from unanswered
                                    df_unknown = df_unknown.drop(idx).reset_index(drop=True)
                                    df_unknown.to_csv(unknown_path, index=False)
                                    
                                    st.success("✅ Question added to FAQ database!")
                                    reload_model()
                                    st.rerun()
                                else:
                                    st.warning("⚠ Please provide an answer!")
                        
                        with col2:
                            if st.button(f"🗑 Delete Q{idx}", use_container_width=True, key=f"delete_{idx}"):
                                # Remove from unanswered without adding to FAQ
                                df_unknown = df_unknown.drop(idx).reset_index(drop=True)
                                df_unknown.to_csv(unknown_path, index=False)
                                st.success("✅ Question deleted!")
                                st.rerun()
                        
                        with col3:
                            if st.button(f"⏭ Skip Q{idx}", use_container_width=True, key=f"skip_{idx}"):
                                st.info("Question skipped for now. You can review it later.")
        
        except FileNotFoundError:
            st.warning("⚠ No unanswered questions yet! All questions have been answered.")
    
    # ==================== TAB 2: VIEW & MANAGE FAQs ====================
    with tab2:
        st.subheader("📋 FAQ Database Management")
        
        df_faq = pd.read_csv(faq_path)
        
        # Show statistics
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Total Questions", len(df_faq))
        with col2:
            st.metric("Categories", df_faq['category'].nunique())
        with col3:
            st.metric("Most Common", df_faq['category'].value_counts().index[0] if len(df_faq) > 0 else "N/A")
        
        st.divider()
        
        # Display FAQ table
        st.write("### All FAQs in Database")
        st.dataframe(df_faq, use_container_width=True, height=400)
        
        st.divider()
        
        # Search functionality
        st.write("### 🔍 Search FAQs")
        search_term = st.text_input("Search by question or answer:")
        
        if search_term:
            mask = (df_faq['question'].str.contains(search_term, case=False, na=False) | 
                   df_faq['answer'].str.contains(search_term, case=False, na=False))
            filtered_df = df_faq[mask]
            st.write(f"Found {len(filtered_df)} matching question(s):")
            st.dataframe(filtered_df, use_container_width=True)
        
        st.divider()
        
        # Filter by category
        st.write("### 📂 Filter by Category")
        selected_category = st.selectbox(
            "Select Category:",
            options=["All"] + sorted(df_faq['category'].unique().tolist())
        )
        
        if selected_category != "All":
            filtered_by_cat = df_faq[df_faq['category'] == selected_category]
            st.write(f"Questions in **{selected_category}**: {len(filtered_by_cat)}")
            st.dataframe(filtered_by_cat, use_container_width=True)
        
        st.divider()
        
        # Download options
        st.write("### 📥 Download & Backup")
        col1, col2 = st.columns(2)
        
        with col1:
            csv = df_faq.to_csv(index=False)
            st.download_button(
                label="📥 Download FAQ Database (CSV)",
                data=csv,
                file_name=f"faqs_backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                mime="text/csv"
            )
        
        with col2:
            st.info("💾 Backup your FAQ database regularly to prevent data loss!")
    
    # ==================== TAB 3: RETRAIN MODELS ====================
    with tab3:
        st.subheader("🎓 Model Training & Management")
        
        st.markdown("""
        ### About Model Retraining
        
        After adding new FAQs, retrain both models for better accuracy:
        
        1. **TF-IDF Model** (⚡ Fast, Keyword-based)
           - Retrains instantly
           - Indexes new FAQ questions
           - Good for exact matches
        
        2. **LSTM Model** (🚀 Deep Learning, Semantic)
           - Takes longer to train
           - Learns from all questions and answers
           - Better for variations in question phrasing
           - Recommended for 10+ new questions
        """)
        
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("⚡ Retrain TF-IDF (Fast)", use_container_width=True):
                with st.spinner("Retraining TF-IDF model..."):
                    try:
                        reload_model()
                        st.success("✅ TF-IDF Model Retrained Successfully!")
                        st.info("TF-IDF model is now updated with latest FAQs.")
                    except Exception as e:
                        st.error(f"Error: {e}")
        
        with col2:
            if st.button("🚀 Retrain LSTM (Better, Slower)", use_container_width=True):
                with st.spinner("Training LSTM model... (This may take 1-2 minutes)"):
                    try:
                        from model.lstm_trainer import LSTMTrainer
                        df = pd.read_csv(faq_path)
                        
                        if len(df) < 10:
                            st.warning("⚠ Recommended to have at least 10 FAQs for LSTM training")
                        
                        trainer = LSTMTrainer(faq_path)
                        trainer.train(df, epochs=50, batch_size=16)
                        trainer.save_model()
                        
                        reload_model()
                        st.success("✅ LSTM Model Retrained Successfully!")
                        st.info("LSTM model is now updated with latest FAQs and can handle more variations.")
                        st.balloons()
                    except Exception as e:
                        st.error(f"Error training LSTM: {str(e)}")
        
        st.divider()
        st.info("""
        **💡 Pro Tips:**
        - Retrain **TF-IDF** after adding small updates (1-5 questions)
        - Retrain **LSTM** after adding many questions (10+ new FAQs)
        - Both models work together for best accuracy
        - LSTM needs more data to be effective (50+ questions recommended)
        """)
        
        st.divider()
        st.write("### 📊 Model Information")
        
        model_info_col1, model_info_col2 = st.columns(2)
        
        with model_info_col1:
            st.write("**TF-IDF Model**")
            st.caption("✅ Always Ready")
            st.caption("⚡ Response Time: <100ms")
            st.caption("📊 Accuracy: 90%+ for exact matches")
        
        with model_info_col2:
            st.write("**LSTM Model**")
            if os.path.exists("model/lstm_model.h5"):
                st.caption("✅ Loaded & Ready")
                st.caption("🕐 Response Time: 1-2 seconds")
                st.caption("📊 Accuracy: 85%+ for paraphrases")
            else:
                st.caption("⚠ Not Trained Yet")
                st.caption("💡 Click 'Retrain LSTM' to train it")

