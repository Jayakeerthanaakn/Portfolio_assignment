# portfolio_ask

A CLI tool to ask questions about your stock portfolio and related news, powered by Claude AI.

## Setup

```bash
pip install -r requirements.txt
export ANTHROPIC_API_KEY=your_api_key_here
```

## Usage

```bash
python main.py "Which of my tech stocks has the best gain?"
python main.py "How did Apple perform this quarter?"
python main.py "What is my total portfolio value in Finance sector?"
```

## Sample Output

```
📌 Query: How did Apple perform this quarter?

🔍 Building context from portfolio and news...
🤖 Asking LLM...

============================================================
ANSWER:
Apple (AAPL) reported Q1 revenue of $124.3 billion, up 8% year-over-year,
with 58 million iPhones sold. In your portfolio, you hold 50 shares bought
at $145.00, currently priced at $189.50 — a gain of 30.7%.

SOURCES: data/portfolio.json, data/news.txt
VALIDATION: [VERIFIED] All numbers traced to source data.
============================================================
```

## File Structure

```
portfolio_ask/
├── main.py          # CLI entry point
├── rag.py           # Context builder (loads & filters data)
├── llm.py           # LLM API call (Claude)
├── validator.py     # Number verification
├── requirements.txt
├── README.md
├── AI_LOG.md
└── data/
    ├── portfolio.json   # Your holdings
    └── news.txt         # Recent financial news
```

## Swapping the LLM

Edit `llm.py`. Replace the `ask_llm` function with any API call (OpenAI, Gemini, etc.) — the interface is just `(query: str, context: str) -> str`.

## Validation Logic

After the LLM answers, `validator.py` extracts all numbers from the answer using regex and checks whether each number exists in the source data (portfolio.json + news.txt). If any number is absent, the result is marked `UNVERIFIED`.