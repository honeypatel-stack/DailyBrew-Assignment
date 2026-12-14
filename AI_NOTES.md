# AI Notes – Daily Brew Assignment

## 1. AI Mistakes and Improvements

### Mistake 1: Missing storage information

The initial chatbot response did not always include the required refrigeration temperature of 2–6°C.

**How I caught it:** I checked the chatbot's response against the knowledge base and expected answer criteria.

**How I fixed it:** I updated the prompt to include the storage temperature and the instruction to finish opened cold brew within 7 days.

### Mistake 2: Incomplete delivery information

The initial chatbot response sometimes mentioned delivery time but missed the shipping time of 1–2 business days.

**How I caught it:** I compared the response with the delivery information in the knowledge base.

**How I fixed it:** I updated the prompt to include both shipping time (1–2 business days) and delivery time (3–7 business days, depending on the pin code).

### Mistake 3: Incorrect language matching

Initially, the chatbot answered Hinglish and Gujarati questions in English.

**How I caught it:** I tested the chatbot with questions written in Hindi and Gujarati using English letters.

**How I fixed it:** I added a prompt instruction asking the chatbot to respond in the same language as the customer whenever possible.

## 2. Decision Against an AI Suggestion

## 2. Decision Against an AI Suggestion

During website development, the AI initially suggested a product layout that did not match my requirements. The first design used a different product display approach, but I wanted both products to appear independently on the same page, with one shared FAQ section and one shared Customer Reviews section.

**What I rejected:** I rejected the initial AI-generated website layout because it did not meet my expected design and content structure.

**What I decided:** I explained my requirements and asked the AI to redesign the website. I chose the layout with two separate product cards and shared FAQ and Customer Reviews sections.

**Reason:** This structure was clearer, displayed both products together, and matched the assignment requirements better.

## 3. What I Learned

- How to connect Python to the Gemini API.
- How to use a JSON knowledge base.
- How to reduce input tokens using retrieval.
- How to evaluate chatbot responses using test questions.
- Why AI-generated answers must be checked against reliable information.
- How prompt improvements can make chatbot responses more accurate and useful.
