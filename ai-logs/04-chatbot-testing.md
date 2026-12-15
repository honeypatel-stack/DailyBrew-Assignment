# Session 04 — Chatbot Testing and Knowledge-Base Checks

**Record type:** Reconstructed development log; not a verbatim transcript.

## Goal
Check that chatbot responses use the Daily Brew knowledge base and preserve important factual details.

## Knowledge-base topics tested
The recorded knowledge base included:
- Cold-brew preparation using a 1:8 coffee-to-water ratio and a 12–16 hour refrigerated steep.
- Cold-brew storage at 2–6°C and finishing an opened product within 7 days.
- Approximate caffeine information for a 200 ml cold brew.
- Coffee-bean storage guidance.
- Shipping and delivery estimates.
- Order tracking, refunds, cancellations, and support handoff.
- Product availability and serving suggestions.
- Health-safety boundaries and a direction to consult a healthcare professional for medical questions.
- An instruction not to guess when the knowledge base does not contain an answer.

## Recorded test observations
The available project history records successful baseline and optimized chatbot tests. It also records specific optimized-run token measurements for several questions:
- Shelf life: 161 input, 24 output, 185 total tokens.
- Caffeine: 189 input, 46 output, 235 total tokens.
- Bean storage: 161 input, 54 output, 215 total tokens.
- Delivery: 144 input, 39 output, 183 total tokens.
- Order tracking: 160 input, 44 output, 204 total tokens.

These are individual observations from an earlier test set, not the final 15-question aggregate.

## Testing principle
Responses were checked against the knowledge base rather than accepted solely because they sounded plausible. Numeric details, unsupported product claims, and medical questions required particular care.
