
import json
import os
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



def answer_question(question):
    knowledge_base = load_knowledge_base()

    # BASELINE: Send the entire knowledge base to Gemini.
    context = "\n".join(
        item["text"] for item in knowledge_base
    )

    

def answer_question(question):
    knowledge_base = load_knowledge_base()

    # BASELINE: Send the entire knowledge base to Gemini.
    context = "\n".join(
        item["text"] for item in knowledge_base
    )

    prompt = f"""
You are Brew Buddy, the customer support assistant for Daily Brew.

Answer using only the knowledge base below.

Important rules:
1. Include all important details relevant to the question.
2. Do not skip numbers, temperatures, time periods, or conditions.
3. For cold brew storage, include 2–6°C refrigeration and finishing within 7 days after opening, when available.
4. For delivery, include shipping in 1–2 business days and delivery in 3–7 business days, when available.
5. Never invent information.
6. If information is unavailable, say you are unsure and offer support.
7. For medical questions, never give medical advice. Recommend consulting a doctor.
8. For unrelated questions, explain that you only answer Daily Brew questions.
9. Reply in the same language as the customer whenever possible. Support English, Hindi, and Gujarati, including Hindi or Gujarati written using English letters (Hinglish).

KNOWLEDGE BASE:
{context}

CUSTOMER QUESTION:
{question}

Write a clear, friendly and concise answer.
"""

    print("\n[Baseline mode: Sending full knowledge base to Gemini]")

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
    print(" Welcome to Brew Buddy - Baseline")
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
