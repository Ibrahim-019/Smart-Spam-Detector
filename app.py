import streamlit as st

# Smart Spam Detector
# Introduction to AI Project

spam_words = [
    "win", "free", "prize", "urgent",
    "claim", "congratulations", "password", "verify"
]

spam_points = [2, 2, 2, 2, 2, 2, 2, 2]


def analyze_message(original_message):
    score = 0
    reasons = []

    message = original_message.lower()

    # Remove common punctuation
    message = message.replace("!", " ")
    message = message.replace(",", " ")
    message = message.replace(".", " ")
    message = message.replace("?", " ")
    message = message.replace(":", " ")

    # Split message into words
    message_words = message.split()

    # Check suspicious keywords
    for i in range(len(spam_words)):
        if spam_words[i] in message_words:
            score += spam_points[i]
            reasons.append(spam_words[i])

    # Check suspicious links
    if "http" in message or "www" in message:
        score += 3
        reasons.append("Suspicious link")

    # Check too many consecutive exclamation marks
    if "!!!" in original_message:
        score += 2
        reasons.append("Too many exclamation marks")

    # Classify message
    if score < 3:
        result = "SAFE"
    elif score <= 5:
        result = "MAYBE SAFE"
    else:
        result = "SPAM"

    return score, result, reasons


st.set_page_config(
    page_title="Smart Spam Detector",
    page_icon="🛡️",
    layout="centered"
)

st.title("🛡️ Smart Spam Detector")
st.caption("Introduction to AI Project")

st.write(
    "Enter a message below. The system checks suspicious keywords, "
    "links, and repeated exclamation marks, then calculates a risk score."
)

message = st.text_area(
    "Enter your message",
    placeholder="Example: Congratulations! You won a free prize!!!",
    height=130
)

if st.button("Analyze Message", type="primary", use_container_width=True):
    if message.strip() == "":
        st.warning("Please enter a message first.")
    else:
        score, result, reasons = analyze_message(message)

        st.subheader("Analysis Result")
        col1, col2 = st.columns(2)
        col1.metric("Risk Score", score)

        if result == "SAFE":
            col2.success(result)
        elif result == "MAYBE SAFE":
            col2.warning(result)
        else:
            col2.error(result)

        st.markdown("**Reasons:**")
        if reasons:
            for reason in reasons:
                st.write(f"- {reason}")
        else:
            st.write("No suspicious signs detected.")

st.divider()
st.subheader("Classification Rules")
st.write("- SAFE: Score below 3")
st.write("- MAYBE SAFE: Score from 3 to 5")
st.write("- SPAM: Score above 5")

with st.expander("How does the scoring work?"):
    st.write("- Each detected suspicious keyword: +2 points")
    st.write("- A message containing 'http' or 'www': +3 points")
    st.write("- Three consecutive exclamation marks (!!!): +2 points")
    st.caption(
        "This is a simple rule-based educational project, not a trained AI model. "
        "It may sometimes classify legitimate messages incorrectly."
    )
