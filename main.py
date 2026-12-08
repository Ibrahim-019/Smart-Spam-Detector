# Smart Spam Detector
# Introduction to AI Project

spam_words = [
    "win", "free", "prize", "urgent",
    "claim", "congratulations", "password", "verify"
]

spam_points = [2, 2, 2, 2, 2, 2, 2, 2]

while True:
    print("\n===== SMART SPAM DETECTOR =====")

    original_message = input("Enter your message (or exit): ")

    if original_message.strip().lower() == "exit":
        print("Program ended.")
        break

    if original_message.strip() == "":
        print("Error: Message cannot be empty!")
        continue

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

    # Display results
    print("\n===== ANALYSIS RESULT =====")
    print("Risk Score:", score)
    print("Classification:", result)
    print("\nReasons:")

    if len(reasons) > 0:
        for reason in reasons:
            print("-", reason)
    else:
        print("No suspicious signs detected.")

    print("===========================")
