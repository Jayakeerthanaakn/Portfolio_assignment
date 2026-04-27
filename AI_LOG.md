# AI_LOG.md — Development Log

## Project: portfolio_ask
## Date: April 2026

---

### Session 1 — Initial Design

**Prompt used:**
> Build a minimal CLI RAG tool for portfolio Q&A with number validation.

**Decision: No vector DB**
Considered FAISS but the dataset is tiny (8 stocks, 1 news file). Simple keyword matching on paragraphs is sufficient and keeps the code beginner-friendly.

**Decision: Anthropic Claude API**
Chose `claude-sonnet-4-20250514` for its strong instruction-following. The `llm.py` file is isolated so swapping providers requires changing only one function.

---

### Session 2 — Validator Design

**Challenge:** LLM sometimes generates numbers not in data (hallucination).

**Solution:** Regex-extract all floats from answer → cross-check against all numeric values in `portfolio.json` + `news.txt`. Used a 0.011 tolerance for floating-point rounding.

**Prompt iteration:**
- v1: "Answer the question using the data." → Too vague, LLM added extra facts.
- v2: "Use ONLY the data below." → Better grounding, fewer hallucinations.
- v3: Added "Be concise and specific. Include relevant numbers." → Cleaner, verifiable answers.

---

### Session 3 — RAG Context Builder

**Decision: Paragraph-level filtering**
Split news by double newlines. Match paragraphs where any 4+ character query word appears. Falls back to full news if nothing matches.

**Issue found:** Short queries like "AAPL?" matched nothing. Fixed by also searching ticker symbols directly.

---

### Known Limitations

- News is static text; no live feed integration.
- Validator flags computed numbers (e.g., portfolio total) as UNVERIFIED because they aren't literally in the raw data — acceptable for this scope.
- No conversation history; each query is stateless.

---

### Validation Test Results

| Query | Status |
|---|---|
| "How many AAPL shares do I own?" | VERIFIED |
| "What was Apple's Q1 revenue?" | VERIFIED |
| "What is my net worth?" (computed) | UNVERIFIED (expected) |
| "How did Tesla do?" | VERIFIED |