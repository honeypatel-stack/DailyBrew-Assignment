
import json
import os

# Load our coffee knowledge base
def load_knowledge_base():
    with open("kb/coffee.json", "r", encoding="utf-8") as file:
        return json.load(file)


# Find information related to the customer's question

def search_knowledge(question, knowledge_base):
    question = question.lower()

    # Ignore common words that do not help identify the topic
    stop_words = {
        "how", "do", "i", "make", "the", "is", "a", "an",
        "does", "what", "in", "at", "to", "for", "of",
        "my", "and", "it", "much"
    }

    # Give important words extra importance
    important_words = {
        "home", "last", "opened", "opening", "caffeine",
        "storage", "refund", "order", "delivery", "medical"
    }

    keywords = [
        word.strip("?!.,") for word in question.split()
        if word.strip("?!.,") not in stop_words
    ]

    # Handle similar words
    synonyms = {
        "opening": "opened",
        "lasts": "last"
    }

    keywords = [synonyms.get(word, word) for word in keywords]

    results = []

    for item in knowledge_base:
        content = (item["topic"] + " " + item["text"]).lower()
        score = 0

        for word in keywords:
            if word in content:
                score += 3 if word in important_words else 1

        if score > 0:
            results.append((score, item))

    results.sort(key=lambda x: x[0], reverse=True)

    # Return only the most relevant result
    if results:
        highest_score = results[0][0]
        return [
            item for score, item in results
            if score == highest_score
        ][:2]

    return []

# Generate a simple answer using relevant knowledge
def generate_answer(question, knowledge):
    if not knowledge:
        return "I'm not sure about that. Let me connect you with our support team."

    context = "\n".join(item["text"] for item in knowledge)

    return (
        "Welcome to Daily Brew! Here is the information I found:\n\n"
        + context
        + "\n\nCan I help you with anything else?"
    )


# Main chatbot function
def answer_question(question):
    knowledge_base = load_knowledge_base()

    relevant_knowledge = search_knowledge(
        question,
        knowledge_base
    )

    answer = generate_answer(question, relevant_knowledge)

    return answer


# Start the chatbot
if __name__ == "__main__":
    print("================================")
    print(" Welcome to Brew Buddy!")
    print(" Your Daily Brew Assistant")
    print("================================")

    while True:
        question = input("\nYou: ")

        if question.lower() in ["exit", "quit", "bye"]:
            print("Brew Buddy: Thank you for visiting Daily Brew!")
            break

        response = answer_question(question)

        print("\nBrew Buddy:", response)
