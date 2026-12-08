# Smart Spam Detector

An introductory AI course project that classifies messages using a simple rule-based scoring system.

## Features

- Detects suspicious keywords.
- Checks for links containing `http` or `www`.
- Checks for three consecutive exclamation marks (`!!!`).
- Calculates a risk score and displays the reasons.

## Classification Rules

| Classification | Score |
|---|---:|
| SAFE | Below 3 |
| MAYBE SAFE | 3 to 5 |
| SPAM | Above 5 |

## Scoring

- Each detected suspicious keyword: +2 points.
- A message containing `http` or `www`: +3 points.
- Three consecutive exclamation marks (`!!!`): +2 points.

The program counts each listed keyword once per message.

## Run locally

Install the dependency:

```bash
pip install -r requirements.txt
```

Run the web demo:

```bash
streamlit run app.py
```

The original command-line version is also included:

```bash
python main.py
```

## Deploy online

1. Upload all project files to a GitHub repository.
2. Open https://share.streamlit.io/ and sign in with GitHub.
3. Choose **Create app**.
4. Select your repository, branch (`main`), and entrypoint file (`app.py`).
5. Click **Deploy**.
6. When deployment finishes, copy the public `streamlit.app` link and share it.

## Important note

This is a beginner educational, rule-based detector. It is not a trained machine-learning model and can make mistakes. A message classified as SAFE is not guaranteed to be safe.
