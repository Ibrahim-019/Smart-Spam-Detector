import pandas as pd
import streamlit as st
from Code import (
    EXCLAMATION_POINTS,
    LINK_POINTS,
    analyze_message,
    classify_message,
    spam_words,
)

st.set_page_config(
    page_title="Smart Spam Detector",
    page_icon="🛡️",
    layout="centered",
)

st.title("🛡️ Smart Spam Detector")
st.caption("Introduction to Artificial Intelligence Project — Detect • Score • Classify")

st.write(
    "Enter a message below. The rule-based system cleans the text, checks suspicious keywords, "
    "links (`http://`, `https://`, `www.`), and repeated exclamation marks (`!!!`), "
    "then calculates a risk score and explains why."
)

message = st.text_area(
    "Enter your message",
    placeholder="Example: WIN a FREE phone now!!! http://bit.ly/x",
    height=130,
)

if st.button("Analyze Message", type="primary", use_container_width=True):
    if message.strip() == "":
        st.warning("Error: Message cannot be empty! Please enter a message first.")
    else:
        score, reasons = analyze_message(message)
        result = classify_message(score)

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
        if len(reasons) > 0:
            for reason in reasons:
                st.write(f"- {reason}")

            chart_rows = []
            for r in reasons:
                parts = r.rsplit(" +", 1)
                if len(parts) == 2 and parts[1].isdigit():
                    chart_rows.append({"Rule / Sign": parts[0], "Points": int(parts[1])})
            if chart_rows:
                st.markdown("**Score Breakdown Chart:**")
                df_chart = pd.DataFrame(chart_rows).set_index("Rule / Sign")
                st.bar_chart(df_chart)
        else:
            st.write("No suspicious signs detected")

st.divider()
st.subheader("Classification Rules")
st.write("- **SAFE:** 0–2 points (Score below 3)")
st.write("- **MAYBE SPAM:** 3–5 points (Score from 3 to 5)")
st.write("- **SPAM:** 6+ points (Score above 5)")

with st.expander("How does the scoring work? (10 Detection Rules)"):
    st.write(
        f"- **Suspicious keywords** ({', '.join(spam_words.keys())}): "
        "**+2 points** each (whole words only, case-insensitive)"
    )
    st.write(f"- **Suspicious link** (`http://`, `https://`, or `www.`): **+{LINK_POINTS} points**")
    st.write(
        f"- **Three or more consecutive exclamation marks** (`!!!`): "
        f"**+{EXCLAMATION_POINTS} points**"
    )
    st.caption(
        "Note: This is a rule-based educational tool, not a trained machine-learning model. "
        "It matches exact words only, so it may misclassify some messages."
    )
