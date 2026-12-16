# 🛡️ Smart Spam Detector

**Introduction to Artificial Intelligence Project**

A transparent, rule-based system for identifying suspicious messages by detecting warning signs, calculating a risk score, and explaining every classification.

---

## 🚀 Features

- **Text Cleaning (`get_words`)**: Converts text to lowercase and removes punctuation/symbols while preserving letters and numbers (`isalnum()`), preventing punctuation like `(FREE)` or `claim-now` from hiding keywords.
- **Keyword Detection (`check_keywords`)**: Checks whole words against a dictionary of 8 suspicious keywords (`win`, `free`, `prize`, `urgent`, `claim`, `congratulations`, `password`, `verify`).
- **Accurate Link Detection (`has_link`)**: Detects `http://`, `https://`, and `www.` without false positives on normal words like `"awww"`.
- **Exclamation Analysis**: Flags three or more consecutive exclamation marks (`!!!`).
- **Explainable Results**: Displays the exact risk score alongside every triggered rule and its points.
- **Built-in Test Suite (`run_tests`)**: Includes 6 automated test cases covering edge cases like punctuation and `"awww"`.
- **Interactive Web Demo (`app.py`)**: Built with **Streamlit** for live demonstrations.

---

## 📊 Detection Rules & Scoring (10 Rules)

| Sign / Rule | Condition | Points |
|---|---|---:|
| **Suspicious Keywords** | `win`, `free`, `prize`, `urgent`, `claim`, `congratulations`, `password`, `verify` (whole words, case-insensitive) | **+2** each |
| **Suspicious Link** | Contains `http://`, `https://`, or `www.` | **+3** |
| **Excessive Exclamation** | Contains `!!!` | **+2** |

---

## 🏷️ Classification Thresholds

| Category | Score Range | Meaning |
|---|---|---|
| **SAFE** | `0 – 2` points | Low risk; few or no suspicious signs detected |
| **MAYBE SPAM** | `3 – 5` points | Moderate risk; requires caution |
| **SPAM** | `6+` points | High risk; strong indicators of spam |

---

## 💻 How to Run Locally

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the Web App (Streamlit Demo)
```bash
streamlit run app.py
```

### 3. Run the Command-Line Version (with Tests)
```bash
python main.py
```
- Type any message to analyze it.
- Type `test` to run all 6 built-in test cases.
- Type `quit` to exit.

---

## ☁️ Deploy Online (Streamlit Community Cloud)

1. Upload all files inside `Smart_Spam_Detector` to a GitHub repository.
2. Go to [share.streamlit.io](https://share.streamlit.io/) and sign in with GitHub.
3. Click **Create app**.
4. Select your repository, branch (`main`), and main file path (`app.py`).
5. Click **Deploy** to get your public shareable link.

---

## 👥 Project Team & Contributions

- **Ibrahim Ramzy** (Section 1) — Keyword rules and scoring
- **Mohamed Ahmed** (Section 3) — Text cleaning and link check
- **Mohamed Rafiq** (Section 3) — Classification and result display
- **Omar Mohamed** (Section 3) — `analyze_message`, main loop, and input handling
- **Mohamed Atef** (Section 3) — Test cases and README
- **Mohamed Taher** (Section 3) — Slides and AI log

---

## ⚠️ Disclaimer

This is a rule-based educational project, not a trained machine-learning model. Because it matches exact words only, it may occasionally misclassify legitimate or cleverly disguised messages.
