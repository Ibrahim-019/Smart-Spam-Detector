# 🛡️ Smart Spam Detector

An explainable, rule-based Python system built for **Introduction to Artificial Intelligence**. It evaluates text messages against 10 explicit rules, calculates a risk score, explains the exact reasons behind the decision, and classifies the message.

---

## ⚙️ How It Works

1. **Text Cleaning (`get_words`)**: Normalizes text to lowercase and strips punctuation so symbols like `(FREE)` or `claim-now` do not hide suspicious words.
2. **Rule Evaluation (`analyze_message`)**:
   - **8 Suspicious Keywords (`+2` pts each)**: `win`, `free`, `prize`, `urgent`, `claim`, `congratulations`, `password`, `verify` (whole-word matching).
   - **Suspicious Links (`+3` pts)**: Detects `http://`, `https://`, or `www.` (avoids false positives like `"awww"`).
   - **Excessive Exclamation (`+2` pts)**: Flags three or more consecutive exclamation marks (`!!!`).
3. **Classification (`classify_message`)**:
   - `0 – 2` points $\rightarrow$ **SAFE**
   - `3 – 5` points $\rightarrow$ **MAYBE SPAM**
   - `6+` points $\rightarrow$ **SPAM**

---

## 🚀 How to Run

### 1. Command-Line Version (`Code.py`)
```bash
python Code.py
```
- Enter any message to analyze its risk score and triggered rules.
- Type `test` to run all 6 built-in test cases.
- Type `quit` to exit.

### 2. Web GUI & Score Chart (`app.py`)
```bash
pip install -r requirements.txt
streamlit run app.py
```

---

## 🧪 Example Output
```text
Enter your message: WIN a FREE phone now!!! http://bit.ly/x

Message: WIN a FREE phone now!!! http://bit.ly/x
Risk score: 9
Reasons: Win +2, Free +2, link +3, many "!" +2
Result: SPAM
```