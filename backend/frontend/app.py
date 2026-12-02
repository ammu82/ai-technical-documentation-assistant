
import streamlit as st
import requests
import speech_recognition as sr
import io
import json

API_URL = "http://127.0.0.1:8000/api/documents"

LANGUAGES = {
    "English 🇬🇧": {"name": "English", "speech": "en-IN"},
    "Telugu తెలుగు": {"name": "Telugu", "speech": "te-IN"},
    "Hindi हिन्दी": {"name": "Hindi", "speech": "hi-IN"},
    "Tamil தமிழ்": {"name": "Tamil", "speech": "ta-IN"},
    "Kannada ಕನ್ನಡ": {"name": "Kannada", "speech": "kn-IN"},
    "Malayalam മലയാളം": {"name": "Malayalam", "speech": "ml-IN"},
}

st.set_page_config(
    page_title="AI Technical Documentation Assistant",
    page_icon="📚",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background-color: #101827;
    color: white;
}
header {
    background-color: #101827;
}
section[data-testid="stSidebar"] {
    background-color: #172338;
}
h1, h2, h3 {
    color: #60A5FA !important;
}
.stButton > button {
    background-color: #2563EB;
    color: white;
    border-radius: 10px;
    border: none;
    font-weight: bold;
}
.stButton > button:hover {
    background-color: #1D4ED8;
    color: white;
}
.stTextInput input {
    background-color: #1E293B;
    color: white;
    border: 1px solid #3B82F6;
}
div[data-testid="stExpander"] {
    background-color: #1E293B;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)


def ask_ai(question, language):
    response = requests.post(
        f"{API_URL}/ask",
        json={
            "question": question,
            "language": language
        },
        timeout=300
    )
    response.raise_for_status()
    return response.json()["answer"]


def speech_to_text(audio_file, language_code):
    recognizer = sr.Recognizer()

    try:
        audio_bytes = audio_file.getvalue()

        with sr.AudioFile(io.BytesIO(audio_bytes)) as source:
            audio = recognizer.record(source)

        return recognizer.recognize_google(
            audio,
            language=language_code
        )

    except sr.UnknownValueError:
        st.error("Voice not understood. Please speak clearly and try again.")
    except sr.RequestError as error:
        st.error(f"Speech recognition service error: {error}")
    except Exception as error:
        st.error(f"Audio error: {error}")

    return ""


def show_voice_output(answer, language_code):
    answer_json = json.dumps(answer, ensure_ascii=False)
    language_json = json.dumps(language_code)

    speech_html = f"""
    <div style="background:#172338;padding:15px;border-radius:10px;">
      <button id="speakBtn"
        style="background:#2563EB;color:white;padding:10px 18px;
        border:0;border-radius:8px;cursor:pointer;">
        🔊 Listen to AI Answer
      </button>

      <button id="stopBtn"
        style="background:#475569;color:white;padding:10px 18px;
        border:0;border-radius:8px;cursor:pointer;">
        ⏹ Stop
      </button>

      <script>
        const answer = {answer_json};
        const language = {language_json};

        document.getElementById("speakBtn").onclick = () => {{
          window.speechSynthesis.cancel();

          const message = new SpeechSynthesisUtterance(answer);
          message.lang = language;
          message.rate = 0.9;

          window.speechSynthesis.speak(message);
        }};

        document.getElementById("stopBtn").onclick = () => {{
          window.speechSynthesis.cancel();
        }};
      </script>
    </div>
    """

    st.components.v1.html(speech_html, height=75)


# Initialize session state
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "question_text" not in st.session_state:
    st.session_state.question_text = ""


# Sidebar
with st.sidebar:
    st.title("📚 Dashboard")
    st.write("AI Technical Documentation Assistant")

    st.divider()

    st.subheader("🌐 Language Settings")

    selected_language_label = st.selectbox(
        "Choose your language",
        list(LANGUAGES.keys())
    )

    selected_language = LANGUAGES[selected_language_label]["name"]
    speech_language = LANGUAGES[selected_language_label]["speech"]

    st.success(f"Selected: {selected_language}")

    if st.button("🗑️ Clear Chat History"):
        st.session_state.chat_history = []
        st.rerun()


# Main page
st.title("📚 AI Technical Documentation Assistant")

st.write(
    "Upload documents and ask questions using AI in six languages."
)

st.info(
    "Supported languages: English, Telugu, Hindi, Tamil, Kannada and Malayalam."
)

st.divider()


# Document upload
st.header("1. 📤 Upload Documents")

uploaded_files = st.file_uploader(
    "Choose PDF or TXT files",
    type=["pdf", "txt"],
    accept_multiple_files=True
)

if st.button("📤 Upload Documents"):
    if uploaded_files:
        try:
            files = [
                ("files", (f.name, f.getvalue(), f.type))
                for f in uploaded_files
            ]

            with st.spinner("Processing documents..."):
                response = requests.post(
                    f"{API_URL}/upload",
                    files=files,
                    timeout=300
                )

            if response.status_code == 200:
                st.success("Documents processed successfully!")
                st.json(response.json())
            else:
                st.error(response.text)

        except requests.exceptions.RequestException as error:
            st.error(f"Upload error: {error}")

    else:
        st.warning("Please select at least one PDF or TXT file.")


st.divider()


# Voice question input
st.header("2. 🎤 Ask Questions")

st.write(f"Question language: **{selected_language}**")

st.subheader("Speak your question")

audio_file = st.audio_input(
    "Record your question"
)

if audio_file is not None:
    if st.button("🎙️ Convert Voice to Text"):
        with st.spinner("Recognizing your voice..."):
            spoken_question = speech_to_text(
                audio_file,
                speech_language
            )

        if spoken_question:
            st.session_state.question_text = spoken_question
            st.success(f"Recognized: {spoken_question}")
            st.rerun()


# Text question input
st.subheader("⌨️ Or type your question")

question = st.text_input(
    "Enter your question",
    key="question_text",
    placeholder="Ask something about your uploaded documents..."
)

if st.button("🤖 Submit Question"):
    if question.strip():
        try:
            with st.spinner(
                f"Generating your answer in {selected_language}..."
            ):
                answer = ask_ai(
                    question.strip(),
                    selected_language
                )

            st.session_state.chat_history.append({
                "question": question,
                "answer": answer,
                "language": selected_language,
                "speech_code": speech_language
            })

            st.success("AI answer generated successfully!")

        except requests.exceptions.RequestException as error:
            st.error(f"Question error: {error}")

    else:
        st.warning("Please enter or speak a question.")


st.divider()


# Latest answer
if st.session_state.chat_history:

    latest = st.session_state.chat_history[-1]

    st.header("3. 💡 Latest AI Answer")

    st.write(f"**Question:** {latest['question']}")

    st.write(f"**Answer Language:** {latest['language']}")

    st.write(latest["answer"])

    show_voice_output(
        latest["answer"],
        latest["speech_code"]
    )

    st.download_button(
        label="⬇️ Download Latest Answer",
        data=latest["answer"],
        file_name="AI_Answer.txt",
        mime="text/plain"
    )


st.divider()


# Chat history
st.header("4. 💬 Chat History")

if st.session_state.chat_history:

    for index, chat in enumerate(st.session_state.chat_history):

        with st.expander(
            f"Question {index + 1}: {chat['question']}"
        ):

            st.write("**Question:**")
            st.write(chat["question"])

            st.write("**Language:**")
            st.write(chat["language"])

            st.write("**AI Answer:**")
            st.write(chat["answer"])

            st.download_button(
                label="⬇️ Download Answer",
                data=chat["answer"],
                file_name=f"AI_Answer_{index + 1}.txt",
                mime="text/plain",
                key=f"download_{index}"
            )

else:
    st.info("No chat history yet. Ask your first question!")


st.divider()

st.caption(
    "AI Technical Documentation Assistant | "
    "Powered by Python, FastAPI, Groq, ChromaDB and Streamlit"
)


