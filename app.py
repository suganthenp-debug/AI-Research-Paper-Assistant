
import streamlit as st
import hashlib
import html
from io import BytesIO

from src.document_processing.pdf_reader import extract_text_from_pdf
from src.document_processing.text_chunker import split_text_into_chunks
from src.embeddings.embedding_generator import EmbeddingGenerator
from src.retrieval.vector_store import VectorStore
from src.generation.rag_pipeline import answer_question


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="ResearchAI | AI Research Assistant",
    page_icon="📄",
    layout="wide"
)


# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>

.stApp {
    background:
        radial-gradient(ellipse at 8% 2%, rgba(37,99,235,0.16), transparent 32%),
        radial-gradient(ellipse at 90% 12%, rgba(124,58,237,0.13), transparent 32%),
        #080e1d !important;
    color: #f8fafc !important;
}

[data-testid="stAppViewContainer"],
[data-testid="stMain"] {
    background: transparent !important;
}

[data-testid="stSidebar"] {
    display: none !important;
}

.block-container {
    max-width: 1050px !important;
    padding-top: 3rem !important;
    padding-bottom: 7rem !important;
}

/* HERO */

.hero-eyebrow {
    color: #60a5fa !important;
    font-size: 0.78rem;
    font-weight: 800;
    letter-spacing: 2.5px;
    margin-bottom: 18px;
}

.hero-title {
    color: #f8fafc !important;
    font-size: clamp(2.8rem, 6vw, 4.4rem);
    font-weight: 850;
    letter-spacing: -2.8px;
    line-height: 1.08;
    margin-bottom: 20px;
}

.gradient-text {
    background: linear-gradient(100deg, #818cf8, #60a5fa, #a78bfa);
    -webkit-background-clip: text;
    background-clip: text;
    -webkit-text-fill-color: transparent;
}

.hero-description {
    color: #b5c0d3 !important;
    font-size: 1.04rem;
    line-height: 1.85;
    max-width: 790px;
    margin-bottom: 25px;
}

/* TAGS */

.pill-container {
    display: flex;
    flex-wrap: wrap;
    gap: 10px;
    margin: 22px 0 35px 0;
}

.hero-pill {
    display: inline-flex;
    align-items: center;
    padding: 9px 15px;
    background: rgba(30,41,59,0.75);
    border: 1px solid rgba(96,165,250,0.22);
    border-radius: 30px;
    color: #dbeafe !important;
    font-size: 0.82rem;
    font-weight: 650;
}

/* ENGINE STATUS */

.engine-label {
    color: #7dd3fc !important;
    font-size: 0.73rem;
    font-weight: 800;
    letter-spacing: 2px;
    margin-bottom: 12px;
}

.engine-card {
    display: flex;
    align-items: center;
    gap: 20px;
    padding: 25px;
    background: linear-gradient(115deg, rgba(30,64,175,0.25), rgba(30,41,59,0.92));
    border: 1px solid rgba(96,165,250,0.32);
    border-radius: 22px;
    box-shadow: 0 15px 45px rgba(0,0,0,0.22);
    margin-bottom: 45px;
}

.engine-icon {
    width: 62px;
    height: 62px;
    min-width: 62px;
    display: flex;
    align-items: center;
    justify-content: center;
    background: linear-gradient(135deg, #2563eb, #6366f1);
    border-radius: 18px;
    color: white;
    font-size: 1.8rem;
    box-shadow: 0 8px 25px rgba(37,99,235,0.35);
}

.engine-title {
    color: #f8fafc !important;
    font-size: 1.1rem;
    font-weight: 800;
    margin-bottom: 5px;
}

.engine-description {
    color: #94a3b8 !important;
    font-size: 0.88rem;
}

/* SECTION HEADINGS */

.section-label {
    color: #60a5fa !important;
    font-size: 0.76rem;
    font-weight: 850;
    letter-spacing: 2px;
    margin-bottom: 10px;
}

.section-title {
    color: #f8fafc !important;
    font-size: 2rem;
    font-weight: 820;
    letter-spacing: -0.8px;
    margin-bottom: 9px;
}

.section-description {
    color: #94a3b8 !important;
    font-size: 0.93rem;
    line-height: 1.75;
    margin-bottom: 23px;
}

/* CARDS */

[data-testid="stVerticalBlockBorderWrapper"] {
    background: linear-gradient(145deg, rgba(24,37,63,0.94), rgba(14,23,42,0.96)) !important;
    border: 1px solid rgba(148,163,184,0.19) !important;
    border-radius: 21px !important;
    padding: 17px !important;
    box-shadow: 0 12px 38px rgba(0,0,0,0.2) !important;
}

.card-heading {
    color: #f1f5f9 !important;
    font-size: 1.12rem;
    font-weight: 800;
    margin-bottom: 8px;
}

.card-description {
    color: #94a3b8 !important;
    font-size: 0.86rem;
    line-height: 1.65;
    margin-bottom: 18px;
}

/* UPLOADER */

[data-testid="stFileUploader"] {
    background: rgba(8,17,35,0.75) !important;
    border: 1px dashed rgba(96,165,250,0.65) !important;
    border-radius: 17px !important;
    padding: 15px !important;
}

[data-testid="stFileUploaderDropzone"] {
    background: rgba(15,29,54,0.85) !important;
    border: 2px dashed #526fa8 !important;
    border-radius: 13px !important;
}

/* BUTTON */

.stButton > button {
    background: linear-gradient(105deg, #2563eb, #4f46e5, #7c3aed) !important;
    color: white !important;
    border: none !important;
    border-radius: 13px !important;
    min-height: 49px !important;
    font-size: 0.95rem !important;
    font-weight: 750 !important;
    box-shadow: 0 7px 24px rgba(79,70,229,0.3) !important;
}

.stButton > button:hover {
    transform: translateY(-2px);
}

/* METRICS */

[data-testid="stMetric"] {
    background: linear-gradient(145deg, rgba(26,43,73,0.96), rgba(13,24,45,0.98)) !important;
    border: 1px solid rgba(96,165,250,0.2) !important;
    border-radius: 19px !important;
    padding: 20px !important;
    min-height: 132px !important;
    box-shadow: 0 9px 28px rgba(0,0,0,0.19) !important;
}

[data-testid="stMetricLabel"],
[data-testid="stMetricLabel"] p {
    color: #a5b4cc !important;
    font-weight: 650 !important;
}

[data-testid="stMetricValue"],
[data-testid="stMetricValue"] div {
    color: #e0e7ff !important;
    font-size: 1.75rem !important;
    font-weight: 850 !important;
    overflow-wrap: anywhere;
}

/* KNOWLEDGE INFO */

.knowledge-info {
    background: linear-gradient(100deg, rgba(29,78,216,0.19), rgba(49,46,129,0.22));
    border: 1px solid rgba(96,165,250,0.35);
    border-radius: 15px;
    padding: 16px 19px;
    color: #bfdbfe !important;
    font-size: 0.89rem;
    line-height: 1.65;
    margin-top: 17px;
    overflow-wrap: anywhere;
}

/* WELCOME CARD */

.welcome-card {
    display: block !important;
    width: 100% !important;
    box-sizing: border-box !important;
    background:
        radial-gradient(circle at 95% 5%, rgba(99,102,241,0.14), transparent 40%),
        rgba(20,32,55,0.96) !important;
    border: 1px solid rgba(129,140,248,0.35) !important;
    border-radius: 20px !important;
    padding: 28px !important;
    margin: 10px 0 25px 0 !important;
    box-shadow: 0 12px 35px rgba(0,0,0,0.18) !important;
}

.welcome-title {
    display: block !important;
    color: #e0e7ff !important;
    font-size: 1.17rem !important;
    font-weight: 800 !important;
    line-height: 1.5 !important;
    margin-bottom: 12px !important;
}

.welcome-description {
    display: block !important;
    color: #b5c0d3 !important;
    font-size: 0.92rem !important;
    line-height: 1.8 !important;
}

.welcome-sample {
    display: block !important;
    color: #93c5fd !important;
    font-size: 0.86rem !important;
    line-height: 1.7 !important;
    margin-top: 17px !important;
    padding-top: 15px !important;
    border-top: 1px solid rgba(148,163,184,0.17) !important;
}

/* CHAT */

.user-bubble {
    display: block;
    width: fit-content;
    max-width: 92%;
    margin: 8px 0 20px auto;
    padding: 14px 19px;
    background: linear-gradient(110deg, #2563eb, #4f46e5);
    border-radius: 18px 18px 5px 18px;
    color: white !important;
    line-height: 1.7;
    overflow-wrap: anywhere;
}

.ai-label {
    color: #a5b4fc !important;
    font-size: 0.98rem;
    font-weight: 800;
    margin-bottom: 13px;
}

.ai-card {
    color: #e2e8f0 !important;
    line-height: 1.8;
    overflow-wrap: anywhere;
}

.ai-card p,
.ai-card li {
    color: #dbe4f0 !important;
    line-height: 1.8;
}

/* SOURCES */

[data-testid="stExpander"] {
    background: rgba(8,17,35,0.75) !important;
    border: 1px solid rgba(129,140,248,0.25) !important;
    border-radius: 14px !important;
}

/* CHAT INPUT */

[data-testid="stChatInput"] {
    background: rgba(12,21,40,0.98) !important;
    border: 1px solid rgba(96,165,250,0.48) !important;
    border-radius: 18px !important;
    box-shadow: 0 0 28px rgba(37,99,235,0.16) !important;
}

[data-testid="stChatInput"] textarea {
    color: #f8fafc !important;
    font-size: 0.96rem !important;
}

[data-testid="stChatInput"] textarea::placeholder {
    color: #8493aa !important;
}

/* ALERTS AND DIVIDERS */

[data-testid="stAlert"] {
    border-radius: 14px !important;
}

hr {
    border-color: rgba(148,163,184,0.14) !important;
    margin-top: 35px !important;
    margin-bottom: 35px !important;
}

/* FOOTER */

.footer-brand {
    color: #c4b5fd !important;
    font-size: 1.15rem;
    font-weight: 850;
    letter-spacing: 1px;
    text-align: center;
    margin-bottom: 8px;
}

.footer-line {
    color: #8b9ab2 !important;
    font-size: 0.83rem;
    text-align: center;
    line-height: 1.9;
}

/* MOBILE */

@media(max-width: 700px) {
    .block-container {
        padding-left: 1rem !important;
        padding-right: 1rem !important;
    }

    .hero-title {
        font-size: 2.65rem;
        letter-spacing: -1.5px;
    }

    .section-title {
        font-size: 1.65rem;
    }

    .hero-pill {
        font-size: 0.74rem;
        padding: 7px 11px;
    }
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "active_file_hash" not in st.session_state:
    st.session_state.active_file_hash = None

if "active_file_name" not in st.session_state:
    st.session_state.active_file_name = None

if "messages" not in st.session_state:
    st.session_state.messages = []


# --------------------------------------------------
# LOAD MODELS AND DATABASE
# --------------------------------------------------

@st.cache_resource
def load_components():

    generator = EmbeddingGenerator()

    database = VectorStore(
        collection_name="research_papers_v2"
    )

    return generator, database


generator, database = load_components()


# --------------------------------------------------
# HERO SECTION
# --------------------------------------------------

st.markdown("""
<div class='hero-eyebrow'>YOUR PERSONAL RESEARCH WORKSPACE</div>

<div class='hero-title'>
    Research smarter.<br>
    <span class='gradient-text'>Discover more.</span>
</div>

<div class='hero-description'>
    Your intelligent research companion. Upload academic papers,
    explore important insights, and get answers from your documents
    with the power of AI.
</div>

<div class='pill-container'>
    <span class='hero-pill'>📄 PDF Intelligence</span>
    <span class='hero-pill'>✨ Gemini Powered</span>
    <span class='hero-pill'>🔍 Semantic Search</span>
    <span class='hero-pill'>⚡ RAG Technology</span>
</div>
""", unsafe_allow_html=True)


# --------------------------------------------------
# AI ENGINE STATUS
# --------------------------------------------------

st.markdown("""
<div class='engine-label'>AI RESEARCH ENGINE</div>

<div class='engine-card'>
    <div class='engine-icon'>✦</div>
    <div>
        <div class='engine-title'>🟢 Research engine ready</div>
        <div class='engine-description'>
            Your knowledge base is active.
        </div>
    </div>
</div>
""", unsafe_allow_html=True)


# --------------------------------------------------
# SECTION 01 - DOCUMENT WORKSPACE
# --------------------------------------------------

st.markdown("""
<div class='section-label'>01 / DOCUMENT WORKSPACE</div>
<div class='section-title'>Upload Research Paper</div>
<div class='section-description'>
    Add your academic PDF and transform it into an intelligent,
    searchable research knowledge base.
</div>
""", unsafe_allow_html=True)


with st.container(border=True):

    st.markdown("""
    <div class='card-heading'>📁 Add your research paper</div>
    <div class='card-description'>
        Upload one PDF at a time. Processing a new paper replaces
        the currently active paper.
    </div>
    """, unsafe_allow_html=True)

    uploaded_file = st.file_uploader(
        "Choose your research paper PDF",
        type=["pdf"],
        accept_multiple_files=False
    )

    if st.button("⚡ Process Research Paper", use_container_width=True):

        if uploaded_file is None:

            st.warning("Please upload a PDF first.")

        else:

            pdf_bytes = uploaded_file.getvalue()
            file_hash = hashlib.sha256(pdf_bytes).hexdigest()

            if (
                file_hash == st.session_state.active_file_hash
                and database.get_total_chunks() > 0
            ):

                st.info("This research paper is already processed.")

            else:

                with st.spinner(f"Processing {uploaded_file.name}..."):

                    try:

                        pages = extract_text_from_pdf(BytesIO(pdf_bytes))

                        all_chunks = []
                        page_numbers = []

                        for page in pages:

                            chunks = split_text_into_chunks(
                                page["text"],
                                chunk_size=1000,
                                chunk_overlap=150
                            )

                            all_chunks.extend(chunks)
                            page_numbers.extend([page["page"]] * len(chunks))

                        if not all_chunks:

                            st.warning(
                                "No extractable text found in this PDF."
                            )

                        else:

                            embeddings = generator.generate_embeddings(
                                all_chunks
                            )

                            database.clear_collection()

                            database.add_chunks(
                                chunks=all_chunks,
                                embeddings=embeddings,
                                source=uploaded_file.name,
                                page_numbers=page_numbers
                            )

                            st.session_state.active_file_hash = file_hash
                            st.session_state.active_file_name = uploaded_file.name
                            st.session_state.messages = []

                            st.success(
                                f"Successfully processed {uploaded_file.name}!"
                            )

                            st.write(f"Chunks stored: {len(all_chunks)}")

                            st.rerun()

                    except Exception as error:

                        st.error(f"Document processing failed: {error}")


# --------------------------------------------------
# SECTION 02 - YOUR RESEARCH DATA
# --------------------------------------------------

st.markdown("---")

st.markdown("""
<div class='section-label'>02 / YOUR RESEARCH DATA</div>
<div class='section-title'>Knowledge Base</div>
<div class='section-description'>
    A live overview of your active research document and indexed content.
</div>
""", unsafe_allow_html=True)


total_chunks = database.get_total_chunks()

active_document = (
    st.session_state.active_file_name
    if st.session_state.active_file_name
    else "None"
)

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("🧡 Total Chunks", total_chunks)

with col2:
    st.metric(
        "📄 Active Document",
        "Uploaded" if st.session_state.active_file_name else "None",
        help=active_document
    )

with col3:
    st.metric("🟢 System Status", "Ready")


if st.session_state.active_file_name:

    safe_filename = html.escape(st.session_state.active_file_name)

    info_message = (
        f"📄 Currently active document: {safe_filename}"
    )

else:

    info_message = (
        "Your knowledge base is waiting. Upload and process "
        "a research paper to activate it."
    )

st.markdown(
    f"<div class='knowledge-info'>{info_message}</div>",
    unsafe_allow_html=True
)


# --------------------------------------------------
# SECTION 03 - AI RESEARCH ASSISTANT
# --------------------------------------------------

st.markdown("---")

st.markdown("""
<div class='section-label'>03 / AI RESEARCH ASSISTANT</div>
<div class='section-title'>Ask Your Research Paper</div>
<div class='section-description'>
    Ask questions, understand complex concepts, and explore your paper
    through an AI-powered research conversation.
</div>
""", unsafe_allow_html=True)


# --------------------------------------------------
# WELCOME CARD
# ENTIRE HTML IS IN ONE MARKDOWN CALL
# --------------------------------------------------

if not st.session_state.messages:

    welcome_card_html = """
    <div class='welcome-card'>
        <div class='welcome-title'>
            ✨ Welcome to your research workspace!
        </div>
        <div class='welcome-description'>
            Your AI assistant is ready to help you explore your research
            paper. Ask about its objectives, methodology, literature
            review, findings, or conclusions.
        </div>
        <div class='welcome-sample'>
            💡 Try asking: What is the main objective of this research paper?
        </div>
    </div>
    """

    st.markdown(
        welcome_card_html,
        unsafe_allow_html=True
    )


# --------------------------------------------------
# CHAT HISTORY
# --------------------------------------------------

for message in st.session_state.messages:

    if message["role"] == "user":

        left_space, right_message = st.columns([1, 4])

        with right_message:

            safe_content = html.escape(message["content"])

            st.markdown(
                f"<div class='user-bubble'>{safe_content}</div>",
                unsafe_allow_html=True
            )

    elif message["role"] == "assistant":

        ai_column, empty_column = st.columns([4, 1])

        with ai_column:

            with st.container(border=True):

                st.markdown(
                    "<div class='ai-label'>🤖 AI Research Assistant</div>",
                    unsafe_allow_html=True
                )

                st.markdown(message["content"])

                sources = message.get("sources", [])

                if sources:

                    with st.expander(
                        f"📚 Sources Used ({len(sources)})"
                    ):

                        for source in sources:

                            st.markdown(
                                f"**{source['source']} — Page {source['page']}**"
                            )

                            st.write(source["text"])
                            st.markdown("---")


# --------------------------------------------------
# CHAT INPUT
# --------------------------------------------------

question = st.chat_input(
    "Ask a question about your uploaded research paper..."
)

if question:

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    if database.get_total_chunks() == 0:

        st.warning(
            "Please upload and process a research paper first."
        )

    else:

        with st.spinner(
            "🤖 Searching your research paper and generating an answer..."
        ):

            try:

                result = answer_question(
                    question=question,
                    vector_store=database,
                    top_k=5
                )

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": result["answer"],
                    "sources": result["sources"]
                })

            except Exception as error:

                st.error(f"Something went wrong: {error}")

    st.rerun()


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.markdown("---")

st.markdown("""
<div class='footer-brand'>✦ ResearchAI</div>

<div class='footer-line'>
    Built with ❤️ using Streamlit + Gemini + ChromaDB
    <br>
    Your intelligent research companion.
</div>
""", unsafe_allow_html=True)
