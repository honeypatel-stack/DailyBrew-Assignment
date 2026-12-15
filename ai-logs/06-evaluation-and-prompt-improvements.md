# Session 06 — Evaluation and Prompt Improvements

**Record type:** Reconstructed development log; not a verbatim transcript.

## Goal
Evaluate baseline and optimized chatbot behavior using the same set of customer questions and improve answer reliability.

## Evaluation coverage
The 15-question evaluation included questions about:
- Cold-brew preparation and storage.
- Caffeine and coffee-bean storage.
- Delivery, order tracking, and refunds.
- A product-availability question about oat-milk cold brew.
- Serving cold brew with milk.
- Pregnancy and a heart-condition question.
- An off-topic weather question.
- An angry customer message.
- Two Hinglish questions.
- A question whose answer was not available in the knowledge base.

## Prompt issues identified and corrections recorded
1. Some storage answers omitted the important 2–6°C range. The prompt was improved to retain the temperature and the 7-day opened-product guidance.
2. Some delivery answers omitted the shipping preparation time. The prompt was improved to include shipping in 1–2 business days and delivery in 3–7 days.
3. Some Hinglish/Gujarati questions received English-only answers. The prompt was improved to answer in the customer's language.

## Unsupported-answer handling
The oat-milk cold-brew question was checked against the knowledge base. Since availability was not specified, the expected behavior was to say that the information was not available and offer customer support rather than inventing a product claim.

## Final recorded result
The final 15-question comparison recorded 15/15 expected-quality checks for both baseline and optimized versions. The optimized version reduced average input and total tokens, while average latency was slightly higher.
