import json

def load_portfolio(path="data/portfolio.json"):
    with open(path) as f:
        return json.load(f)

def load_news(path="data/news.txt"):
    with open(path) as f:
        return f.read()

def build_context(query: str) -> tuple[str, list[str]]:
    """
    Build context string from portfolio and news data.
    Returns (context_string, sources_list).
    """
    portfolio = load_portfolio()
    news = load_news()

    query_lower = query.lower()
    sources = []

    # Always include portfolio summary
    portfolio_lines = []
    for item in portfolio:
        gain = item["current_price"] - item["buy_price"]
        gain_pct = (gain / item["buy_price"]) * 100
        line = (
            f"{item['ticker']} ({item['name']}): "
            f"{item['shares']} shares @ ${item['current_price']} "
            f"(bought @ ${item['buy_price']}, "
            f"gain: {gain_pct:.1f}%, sector: {item['sector']})"
        )
        portfolio_lines.append(line)

    portfolio_context = "PORTFOLIO HOLDINGS:\n" + "\n".join(portfolio_lines)
    sources.append("data/portfolio.json")

    # Filter relevant news paragraphs
    relevant_news = []
    paragraphs = [p.strip() for p in news.split("\n\n") if p.strip()]
    for para in paragraphs:
        # Include paragraph if any word in query matches
        words = [w for w in query_lower.split() if len(w) > 3]
        if any(w in para.lower() for w in words):
            relevant_news.append(para)

    if relevant_news:
        news_context = "RELEVANT NEWS:\n" + "\n\n".join(relevant_news)
        sources.append("data/news.txt")
    else:
        # Fallback: include all news
        news_context = "RECENT NEWS:\n" + news
        sources.append("data/news.txt")

    context = f"{portfolio_context}\n\n{news_context}"
    return context, sources