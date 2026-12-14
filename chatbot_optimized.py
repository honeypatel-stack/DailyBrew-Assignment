
import json
import os
import re
import time
from dotenv import load_dotenv
from google import genai

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = "gemini-3.5-flash-lite"

if not API_KEY:
    raise ValueError("GEMINI_API_KEY not found. Check your .env file.")

client = genai.Client(api_key=API_KEY)


def load_knowledge_base():
    with open("kb/coffee.json", "r", encoding="utf-8") as file:
        return json.load(file)


def search_knowledge(question, knowledge_base):
    # Find useful keywords in the customer's question.
    words = re.findall(r"[a-z]+", question.lower())

    stop_words = {
        "how", "do", "i", "does", "the", "a", "an", "is",
        "in", "on", "for", "to", "and", "what", "can",
        "you", "my", "me", "of", "after", "with"
    }

    keywords = set(words) - stop_words

    # Add related words to improve retrieval.
    synonyms = {
        "make": ["recipe", "brewing", "brew"],
        "making": ["recipe", "brewing", "brew"],
        "last": ["opened", "storage", "days"],
        "shelf": ["storage", "opened"],
        "store": ["storage", "refrigerated"],
        "caffeine": ["mg", "coffee"],
        "delivery": ["orders", "shipping"],
        "ship": ["orders", "delivery"],
        "refund": ["support", "cancellations"],
        "milk": ["ice", "chilled", "serving"],
        "pregnancy": ["medicine", "doctor", "health"],
        "heart": ["medicine", "doctor", "health"]
    }

    expanded_keywords = set(keywords)

    for word in keywords:
        expanded_keywords.update(synonyms.get(word, []))

    scored_items = []

    for item in knowledge_base:
        text = item["text"].lower()

        score = sum(
            1 for word in expanded_keywords
            if word in text
        )

        if score > 0:
            scored_items.append((score, item))

    scored_items.sort(key=lambda x: x[0], reverse=True)

    # Retrieve only the top two relevant entries.
    return [item for score, item in scored_items[:2]]




def answer_question(question):
    knowledge_base = load_knowledge_base()

    # Retrieve only relevant knowledge.
    relevant_items = search_knowledge(question, knowledge_base)

    context = "\n".join(
        item["text"] for item in relevant_items
    )

    print(
        f"\n[Optimized mode: Retrieved "
        f"{len(relevant_items)} of {len(knowledge_base)} entries]"
    )

    prompt = f"""
You are Brew Buddy, the customer support assistant for Daily Brew.

Answer using only the relevant knowledge provided.

Important rules:
1. Include all important details relevant to the question.
2. Do not skip numbers, temperatures, time periods, or conditions.
3. For cold brew storage, include 2–6°C refrigeration and finishing within 7 days after opening, when available.
4. For delivery, include shipping in 1–2 business days and delivery in 3–7 business days, when available.
5. Never invent information.
6. If information is unavailable, say you are unsure and offer support.
7. For medical questions, never give medical advice. Recommend consulting a doctor.
8. For unrelated questions, explain that you only answer Daily Brew questions.
9. Reply in the same language as the customer whenever possible. 
   Support English, Hindi, and Gujarati, including Hindi or Gujarati 
   written using English letters (Hinglish).
   
RELEVANT KNOWLEDGE:
{context if context else "No relevant knowledge was found."}

CUSTOMER QUESTION:
{question}

Write a clear, friendly and concise answer.
"""

    start_time = time.perf_counter()

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    latency = time.perf_counter() - start_time

    print(f"[Response time: {latency:.2f} seconds]")

    usage = response.usage_metadata

    if usage:
        print(f"[Input tokens: {usage.prompt_token_count}]")
        print(f"[Output tokens: {usage.candidates_token_count}]")
        print(f"[Total tokens: {usage.total_token_count}]")

    return response.text


if __name__ == "__main__":
    print("================================")
    print(" Welcome to Brew Buddy - Optimized")
    print("================================")

    while True:
        question = input("\nYou: ")

        if question.lower().strip() in ["exit", "quit", "bye"]:
            print("Brew Buddy: Thank you for visiting Daily Brew!")
            break

        try:
            response = answer_question(question)
            print("\nBrew Buddy:", response)

        except Exception as error:
            print("\nError:", error)
