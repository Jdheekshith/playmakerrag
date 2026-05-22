import streamlit as st
import requests

st.set_page_config(
    page_title="PlayMaker GPT",
    page_icon="⚽",
    layout="centered",
    initial_sidebar_state="expanded",
)

if "history" not in st.session_state:
    st.session_state.history = []

API_URL = "http://127.0.0.1:5000/ask"
RELATED_PROMPTS = [
    "Can you explain that in simpler terms?",
    "What are the key benefits of this sports strategy?",
    "How does this training tip apply to beginners?",
    "Which equipment is best for my goal?",
    "What should I focus on first to improve?",
]

st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(135deg, #0f172a 0%, #1d4ed8 45%, #38bdf8 100%);
    }
    .block-container {
        padding-top: 1.5rem;
        padding-bottom: 2rem;
        padding-left: 2rem;
        padding-right: 2rem;
    }
    .hero-card {
        background: rgba(15, 23, 42, 0.98);
        border: 1px solid rgba(59, 130, 246, 0.45);
        border-radius: 28px;
        padding: 32px;
        box-shadow: 0 30px 80px rgba(15, 23, 42, 0.18);
    }
    .large-title {
        color: #f8fafc;
        font-size: 3rem;
        font-weight: 800;
        margin-bottom: 0.4rem;
    }
    .subtitle {
        color: #c7d2fe;
        font-size: 1.1rem;
        line-height: 1.8;
    }
    .card-box {
        background: linear-gradient(135deg, rgba(56, 189, 248, 0.12), rgba(16, 185, 129, 0.12));
        border: 1px solid rgba(148, 163, 184, 0.28);
        border-radius: 22px;
        padding: 22px;
        margin-bottom: 1.1rem;
        color: #0f172a;
    }
    .sidebar .sidebar-content {
        background: rgba(15, 23, 42, 0.95);
        border-radius: 22px;
        box-shadow: 0 24px 60px rgba(15, 23, 42, 0.22);
    }
    .sidebar .sidebar-content h2,
    .sidebar .sidebar-content h3,
    .sidebar .sidebar-content p,
    .sidebar .sidebar-content div {
        color: #f8fafc;
    }
    .stButton>button {
        background: linear-gradient(90deg, #38bdf8 0%, #22c55e 100%);
        color: white;
        border: none;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

with st.container():
    st.markdown(
        """
        <div class="hero-card">
            <div class="large-title">⚽ PlayMaker GPT</div>
            <div class="subtitle">
                A modern sports assistant powered by retrieval-augmented AI. Ask about cricket, football, badminton, gear, players, tactics, and more.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with st.sidebar:
    st.header("How to use")
    st.markdown(
        """
        1. Type a sports question.
        2. Press **Ask AI**.
        3. Review the answer and recent history.
        """
    )
    st.write("---")
    st.subheader("Example prompts")
    st.markdown("• Who is the best cricket captain of all time?")
    st.markdown("• What qualities make a great football striker?")
    st.markdown("• Which badminton racket is best for beginners on a budget?")
    st.markdown("• How should a tennis player improve consistency in serves?")
    st.markdown("• What are the top recovery tips after an intense workout?")
    st.markdown("• Recommend running shoes for speed and comfort.")
    st.markdown("• Explain the differences between cricket batting styles.")
    st.markdown("• What training drills help a basketball guard with agility?")
    st.markdown("• How can a swimmer build endurance for long-distance races?")
    st.markdown("• Best nutrition plan for a marathon runner.")
    st.markdown("• What are key strategies for winning a volleyball match?")
    st.markdown("• How do you choose the right soccer cleats for firm ground?")
    st.markdown("• What warm-up routine is best before a heavy training day?")
    st.markdown("• How can strength training reduce sports injuries?")
    st.markdown("• Which drills help improve tennis serve accuracy?")
    st.markdown("• What should a beginner cyclist focus on when climbing hills?")
    st.write("---")
    st.caption("Make sure the backend server is running at 127.0.0.1:5000.")

with st.container():
    st.markdown("### Ask your sports question")
    with st.form(key="ask_form"):
        question = st.text_area(
            "Your question",
            placeholder="e.g. What are the best football shoes for speed?",
            height=140,
        )
        col1, col2 = st.columns([1, 1])
        with col1:
            ask_button = st.form_submit_button("Ask AI")
        with col2:
            clear_button = st.form_submit_button("Clear history")

if clear_button:
    st.session_state.history = []
    st.success("Conversation history cleared.")

if ask_button:
    if not question.strip():
        st.warning("Please enter a question before asking.")
    else:
        with st.spinner("Generating your sports answer..."):
            try:
                response = requests.post(
                    API_URL,
                    json={"question": question},
                    timeout=30,
                )
                data = response.json()

                if response.status_code != 200:
                    st.error(data.get("error", f"Backend returned {response.status_code}"))
                else:
                    answer = data.get("answer", "No answer returned.")
                    st.markdown("## Answer")
                    st.markdown(
                        f"""
                        <div class='card-box'>
                            <strong>Q:</strong> {question}
                            <br><br>
                            <strong>A:</strong> {answer}
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )
                    st.markdown("### Not relevant? Try a related question:")
                    for prompt in RELATED_PROMPTS:
                        st.markdown(f"- {prompt}")
                    st.session_state.history.insert(0, {"question": question, "answer": answer})
            except requests.exceptions.RequestException as exc:
                st.error(f"Request failed: {exc}")
            except ValueError:
                st.error("Invalid response from the backend.")

if st.session_state.history:
    st.markdown("---")
    st.markdown("## Recent questions")
    for item in st.session_state.history[:5]:
        with st.expander(item["question"]):
            st.markdown(
                f"""
                <div class='card-box'>
                    {item['answer']}
                </div>
                """,
                unsafe_allow_html=True,
            )
