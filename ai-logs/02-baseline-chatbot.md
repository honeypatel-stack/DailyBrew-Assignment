# Session 02 — Create a Baseline Chatbot

**Record type:** Reconstructed development log; not a verbatim transcript.

## Goal
Create a working baseline version of the Daily Brew coffee chatbot before optimizing it.

## Work recorded
- The project used a Python chatbot and a coffee knowledge base stored in `kb/coffee.json`.
- The baseline design supplied the complete knowledge base to the chatbot for each question.
- The knowledge base contained 15 entries covering brewing, storage, caffeine, products, orders, offers, health-safety boundaries, and customer support.
- A baseline test was run with the question: “How do I make cold brew at home?”
- The successful test displayed the full 15-entry knowledge base in the context supplied for answering.

## Preserved observation
The available history records that the baseline test succeeded and that all 15 knowledge-base entries were shown for the cold-brew question.

## Initial limitations
At this stage, token/cost measurements and full LLM integration had not yet been completed. This baseline was intended to provide a comparison point for later optimization.

## Files associated with this work
- `chatbot_baseline.py`
- `kb/coffee.json`
