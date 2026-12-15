# Session 05 — Chatbot Retrieval Optimization

**Record type:** Reconstructed development log; not a verbatim transcript.

## Goal
Reduce the amount of knowledge-base context sent to Gemini for each question.

## Baseline approach
The baseline chatbot supplied the entire 15-entry knowledge base with every request.

## Optimized approach
The optimized chatbot used keyword and synonym matching to identify relevant knowledge-base entries and supplied a maximum of two entries to the model.

## Recorded comparison
An earlier comparison preserved in the conversation history reported:
- Baseline: 454 input tokens, 83 output tokens, 537 total tokens, 1.32 seconds.
- Optimized: 187 input tokens, 59 output tokens, 246 total tokens, 2.20 seconds.

That earlier run showed a reduction of 291 total tokens, but the optimized run was not faster.

The final 15-question evaluation was later recorded separately in the project documentation:
- Baseline average input tokens: 581.9.
- Optimized average input tokens: 302.3.
- Baseline average total tokens: 633.5.
- Optimized average total tokens: 357.1.
- Input-token reduction: 48.1%.
- Total-token reduction: 43.6%.
- Average latency: baseline 1.21 seconds; optimized 1.27 seconds.
- Both versions: 15/15 expected-quality checks passed.

The final measurements are distinct from the earlier single-comparison run and should not be mixed together.

## Decision
The optimization focused on reducing context and token use. It did not claim a latency improvement because the measured optimized latency was slightly higher.
