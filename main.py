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
            reasons.append(word.capitalize() + " +" + str(points))

    return score


# Function 3: Check for links
def has_link(original_message):

    message = original_message.lower()

    return "http://" in message or "https://" in message or "www." in message


# Function 4: Analyze the message
# Returns the score and the list of reasons
def analyze_message(original_message):

    score = 0
    reasons = []

    message_words = get_words(original_message)

    # Check keywords
    score += check_keywords(message_words, reasons)

    # Check suspicious links
    if has_link(original_message):
        score += LINK_POINTS
        reasons.append("link +" + str(LINK_POINTS))

    # Check exclamation marks
    if "!!!" in original_message:
        score += EXCLAMATION_POINTS
        reasons.append('many "!" +' + str(EXCLAMATION_POINTS))

    return score, reasons


# Function 5: Classify the message
def classify_message(score):

    if score < 3:
        return "SAFE"

    elif score <= 5:
        return "MAYBE SPAM"

    else:
        return "SPAM"


# Function 6: Display the result
def display_result(original_message, score, result, reasons):

    print("\nMessage:", original_message)
    print("Risk score:", score)

    if len(reasons) > 0:
        print("Reasons:", ", ".join(reasons))
    else:
        print("Reasons: No suspicious signs detected")

    print("Result:", result)


# Function 7: Run test cases (expected result vs actual result)
def run_tests():

    # (message, expected score, expected result)
    test_cases = [
        ("Hello, how are you?", 0, "SAFE"),
        ("Free prize", 4, "MAYBE SPAM"),
        ("(FREE) offer; claim-now", 4, "MAYBE SPAM"),
        ("Urgent: verify your password now", 6, "SPAM"),
        ("WIN a FREE phone now!!! http://bit.ly/x", 9, "SPAM"),
        ("awww cute", 0, "SAFE"),
    ]

    passed = 0

    print("\n--- Test cases ---")

    for message, expected_score, expected_result in test_cases:

        score, reasons = analyze_message(message)
        result = classify_message(score)

        if score == expected_score and result == expected_result:
            status = "PASS"
            passed += 1
        else:
            status = "FAIL"

        print("\nMessage:", message)
        print("Expected:", expected_score, expected_result)
        print("Actual:  ", score, result)
        print("Status:  ", status)

    print("\nPassed", passed, "of", len(test_cases), "tests")


# Main Program
def main():

    print("Smart Spam Detector (type 'test' to run test cases, 'quit' to exit)")

    while True:

        original_message = input("\nEnter your message: ")

        if original_message.strip().lower() == "quit":
            print("Goodbye!")
            break

        if original_message.strip().lower() == "test":
            run_tests()
            continue

        if original_message.strip() == "":
            print("Error: Message cannot be empty!")
            continue

        score, reasons = analyze_message(original_message)
        result = classify_message(score)
        display_result(original_message, score, result, reasons)


if __name__ == "__main__":
    main()
