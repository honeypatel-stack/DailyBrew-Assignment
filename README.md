# Daily Brew – Brew Buddy Chatbot Optimization

## Project Overview

Brew Buddy is an AI-powered customer support chatbot for Daily Brew. It answers customer questions about coffee products, brewing methods, storage, caffeine, and orders.

This project compares a baseline chatbot with an optimized chatbot to reduce API token usage while maintaining answer quality.

## Technologies Used

- Python
- Google Gemini API (`gemini-3.5-flash-lite`)
- JSON knowledge base
- Keyword-based retrieval
- python-dotenv for environment variable management

## Project Structure

```text
DailyBrew-Assignment/
│
├── kb/
│   └── coffee.json
│
├── eval/
│   ├── questions.txt
│   └── expected.md
│
├── ai-logs/
│
├── website/
│
├── chatbot.py
├── chatbot_baseline.py
├── chatbot_optimized.py
├── test_gemini.py
├── AGENTS.md
├── AI_NOTES.md
├── README.md
└── .gitignore
```

## How to Run the Project

### 1. Install dependencies

```bash
python -m pip install google-genai python-dotenv
```

### 2. Configure the API key

Create a `.env` file in the project root:

```text
GEMINI_API_KEY=api_key_here
```

Never upload your actual API key to GitHub.

### 3. Run the baseline chatbot

```bash
python chatbot_baseline.py
```

The baseline chatbot sends the full knowledge base to Gemini for every question.

### 4. Run the optimized chatbot

```bash
python chatbot_optimized.py
```

The optimized chatbot retrieves up to two relevant knowledge-base entries before sending the question to Gemini.

## Optimization Approach

The main optimization is keyword-based knowledge retrieval.

- Baseline: Sends all 15 knowledge-base entries to the model.
- Optimized: Retrieves up to two relevant entries out of 15.
- This reduces unnecessary context sent to the model.

## Evaluation Results

Both versions were evaluated using the same 15 questions.

| Metric | Baseline | Optimized |
|---|---:|---:|
| Average input tokens | 581.9 | 302.3 |
| Average output tokens | 51.5 | 54.9 |
| Average total tokens | 633.5 | 357.1 |
| Average latency | 1.21 sec | 1.27 sec |
| Answer quality | 15/15 | 15/15 |
| Estimated cost per 1,000 questions | ₹28.03 | ₹21.05 |

### Key Findings

- Optimized retrieval reduced average input tokens by 48.1%.
- Average total tokens decreased by 43.6%.
- Both versions achieved 15/15 correct answers.
- Optimized response time was slightly slower in this test.
- The oat milk question replaced the original question 8 and was tested separately in both versions.

### Cost Calculation

Estimated cost =
(input tokens × input price + output tokens × output price)
÷ 1,000,000 × 1,000 × USD-to-INR rate

Pricing used: Gemini 3.5 Flash-Lite standard paid tier.
Input: $0.30 per 1 million tokens.
Output: $2.50 per 1 million tokens.
USD-to-INR reference rate: ₹92.39.

These are estimated paid-tier costs, not actual charges.

## Limitations

- Keyword-based retrieval may miss relevant information when customers use unexpected wording.
- The chatbot depends on the information available in the knowledge base.
- Order tracking and support handover are demonstrations; no live order-management system is connected.

## Future Improvements

- Improve retrieval using semantic search.
- Connect a real order-management system.
- Add more customer questions and knowledge-base entries.
- Improve multilingual support.
- Enhance the responsive product website with real product images and additional features.

## Security

The API key is stored in a local `.env` file and excluded from Git using `.gitignore`.
