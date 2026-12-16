import streamlit as st

# Smart Spam Detector
# Introduction to AI Project

# Each suspicious word and its points
spam_words = {
    "win": 2,
    "free": 2,
    "prize": 2,
    "urgent": 2,
    "claim": 2,
    "congratulations": 2,
    "password": 2,
    "verify": 2,
}

LINK_POINTS = 3
EXCLAMATION_POINTS = 2


# Function 1: Turn the message into a clean list of words
def get_words(original_message):
    message = original_message.lower()
    cleaned = ""

    # Keep letters and numbers only, replace everything else with a space
    for character in message:
        if character.isalnum():
            cleaned += character
        else:
            cleaned += " "

    return cleaned.split()


# Function 2: Check suspicious keywords
def check_keywords(message_words, reasons):
    score = 0
    for word, points in spam_words.items():
        if word in message_words:
            score += points
            reasons.append(f"{word.capitalize()} (+{points} pts)")
    return score


# Function 3: Check for links
def has_link(original_message):
    message = original_message.lower()
    return "http://" in message or "https://" in message or "www." in message


# Function 4: Analyze the message
def analyze_message(original_message):
    score = 0
    reasons = []

    message_words = get_words(original_message)

    # Check keywords
    score += check_keywords(message_words, reasons)

    # Check suspicious links
    if has_link(original_message):
        score += LINK_POINTS
        reasons.append(f"Suspicious link (+{LINK_POINTS} pts)")

    # Check too many consecutive exclamation marks
    if "!!!" in original_message:
        score += EXCLAMATION_POINTS
        reasons.append(f"Too many exclamation marks '!!!' (+{EXCLAMATION_POINTS} pts)")

    # Classify message
    if score < 3:
        result = "SAFE"
    elif score <= 5:
        result = "MAYBE SPAM"
    else:
        result = "SPAM"

    return score, result, reasons


# Streamlit UI Configuration
st.set_page_config(
    page_title="Smart Spam Detector",
    page_icon="🛡️",
    layout="centered"
)

st.title("🛡️ Smart Spam Detector")
st.caption("Introduction to AI Project — Interactive Demo")

st.write(
    "Enter a message below. The system checks suspicious keywords, "
    "links, and repeated exclamation marks, then calculates a risk score."
)

message = st.text_area(
    "Enter your message",
    placeholder="Example: WIN a FREE phone now!!! http://bit.ly/x",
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
        elif result == "MAYBE SPAM":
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
st.write("- **SAFE:** Score below 3 (0–2 points)")
st.write("- **MAYBE SPAM:** Score from 3 to 5 points")
st.write("- **SPAM:** Score above 5 (6+ points)")

with st.expander("How does the scoring work?"):
    st.write("- Each detected suspicious keyword: **+2 points**")
    st.write("- A message containing `http://`, `https://`, or `www.`: **+3 points**")
    st.write("- Three or more consecutive exclamation marks (`!!!`): **+2 points**")
    st.caption(
        "This is a simple rule-based educational project, not a trained AI model. "
        "It may sometimes classify legitimate messages incorrectly."
    )
