# AGENTS.md

## Project Overview
This project is part of the Daily Brew internship assignment. It contains a Python coffee-support chatbot and a responsive coffee product website.

## Project Structure
- `chatbot.py` – Main chatbot.
- `chatbot_baseline.py` – Baseline chatbot using the full knowledge base.
- `chatbot_optimized.py` – Optimized chatbot using keyword-based retrieval.
- `kb/` – Coffee knowledge base in JSON format.
- `eval/` – Evaluation questions and expected answers.
- `website/` – Product website files.
- `ai-logs/` – AI development session logs.
- `AI_NOTES.md` – AI mistakes, corrections and engineering decisions.
- `README.md` – Project overview, setup and evaluation results.

## Development Guidelines
1. Use the existing project structure.
2. Keep product information in JSON files.
3. Keep the website responsive on desktop and mobile.
4. Do not invent product details or customer information.
5. The chatbot must use the knowledge base to answer coffee-related questions.
6. If information is unavailable, the chatbot should clearly say so rather than guessing.
7. Medical questions must be handled safely without giving medical advice.
8. Off-topic questions should be politely declined.
9. Keep API keys and secrets in `.env`. Never commit them to GitHub.
10. Keep baseline and optimized chatbot versions separate for fair evaluation.

## Testing Guidelines
- Test chatbot responses using `eval/questions.txt`.
- Compare baseline and optimized versions using the same questions.
- Record token usage, response time and answer quality.
- Test the website on desktop and mobile.
- Check that the offer banner hides after its expiry date.

## Important
Prefer simple, readable code suitable for a beginner-level project. Document changes and report test results honestly.