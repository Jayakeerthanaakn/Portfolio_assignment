import re
import json

def extract_numbers(text: str) -> list[float]:
    """Extract all numbers from text."""
    # Match integers and decimals (ignore leading $ or %)
    raw = re.findall(r"\d+(?:\.\d+)?", text)
    return [float(n) for n in raw]

def load_all_numbers(portfolio_path="data/portfolio.json", news_path="data/news.txt") -> set[float]:
    """Collect all numbers present in source data."""
    numbers = set()

    with open(portfolio_path) as f:
        portfolio = json.load(f)
    for item in portfolio:
        for val in item.values():
            if isinstance(val, (int, float)):
                numbers.add(float(val))

    with open(news_path) as f:
        news = f.read()
    for n in extract_numbers(news):
        numbers.add(n)

    return numbers

def validate(answer: str) -> dict:
    """
    Check if numbers in the LLM answer exist in source data.
    Returns dict with status and reason.
    """
    answer_numbers = extract_numbers(answer)

    if not answer_numbers:
        return {"status": "VERIFIED", "reason": "No numbers in answer to verify."}

    source_numbers = load_all_numbers()

    # Allow small tolerance for rounding
    def near_match(n: float, source: set[float]) -> bool:
        return any(abs(n - s) < 0.011 for s in source)

    unverified = [n for n in answer_numbers if not near_match(n, source_numbers)]

    if unverified:
        return {
            "status": "UNVERIFIED",
            "reason": f"Number(s) not found in data: {unverified}"
        }

    return {"status": "VERIFIED", "reason": "All numbers traced to source data."}