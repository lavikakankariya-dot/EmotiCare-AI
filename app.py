
import streamlit as st
import joblib

st.set_page_config(
    page_title="EmotiCare AI",
    page_icon="💚",
    layout="centered"
)

@st.cache_resource
def load_model():
    return joblib.load("models/emotion_model.pkl")

model = load_model()

st.title("💚 EmotiCare AI")
st.subheader("A little understanding. A more supportive conversation.")

st.write(
    "Share how you're feeling. EmotiCare AI will identify "
    "possible emotional cues and offer a supportive response."
)

st.info(
    "This is an educational prototype, not a medical tool. "
    "It cannot diagnose conditions or replace professional support."
)

message = st.text_area(
    "How are you feeling today?",
    placeholder="Write a few words about your day..."
)

def needs_human_support(message):
    phrases = [
        "i feel unsafe",
        "i might hurt myself",
        "i cannot keep myself safe",
        "i need urgent help",
        "someone is hurting me"
    ]
    return any(p in message.lower() for p in phrases)

responses = {
    "happy": "It's lovely that you're feeling positive! What made your day special?",
    "sad": "I'm sorry today feels difficult. Would you like to talk about it?",
    "stress": "It sounds like you have a lot on your mind. Try focusing on one manageable task at a time.",
    "anger": "It sounds frustrating. Taking a pause may help you think through the situation.",
    "fear": "It sounds like something is making you nervous. Breaking it into smaller steps may help.",
    "neutral": "Thanks for sharing. How has your day been so far?"
}

if st.button("Understand my feelings"):
    if not message.strip():
        st.warning("Please enter a message first.")

    elif needs_human_support(message):
        st.warning(
            "Your safety matters. Please tell a trusted adult or "
            "someone who can support you right now. If there is "
            "immediate danger, contact local emergency services. "
            "This chatbot cannot provide emergency care."
        )

    else:
        emotion = model.predict([message])[0]

        st.success("Possible emotional cue: " + emotion.title())
        st.write("### EmotiCare's response")
        st.write(responses[emotion])

st.divider()
st.caption(
    "EmotiCare AI | Educational prototype | "
    "Not a diagnostic or emergency service"
)
