# Session 03 — Gemini API Integration

**Record type:** Reconstructed development log; not a verbatim transcript.

## Goal
Connect the Python chatbot to Gemini so that answers could be generated using the coffee knowledge base.

## Work recorded
- The project used the Google Gen AI Python package and `python-dotenv`.
- The API key was stored in a local `.env` file rather than hard-coded into the application.
- `.env` was added to `.gitignore` so the local credential file would not be committed.
- A separate `test_gemini.py` script was used to check the API connection.
- The selected model recorded in the project history was `gemini-3.5-flash-lite`.

## Security and verification decisions
- The API key was kept out of source code and out of the repository.
- A key was later found exposed in a README example during GitHub push protection. That exposed key was revoked, a replacement key was created, and the README example was changed to a placeholder.
- The original local Git commit was amended before the successful push, so the exposed value was not retained in the pushed commit history.

## Files associated with this work
- `test_gemini.py`
- `.env` (local only; excluded from version control)
- `.gitignore`
- `chatbot_baseline.py`
- `chatbot_optimized.py`
