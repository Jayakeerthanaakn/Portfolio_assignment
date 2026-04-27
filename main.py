#!/usr/bin/env python3
import sys
from rag import build_context
from llm import ask_llm
from validator import validate

def main():
    if len(sys.argv) < 2:
        print("Usage: python main.py \"your question here\"")
        sys.exit(1)

    query = " ".join(sys.argv[1:])

    print(f"\n📌 Query: {query}\n")
    print("🔍 Building context from portfolio and news...")

    context, sources = build_context(query)

    print("🤖 Asking LLM...\n")
    answer = ask_llm(query, context)

    result = validate(answer)

    print("=" * 60)
    print("ANSWER:")
    print(answer)
    print()
    print(f"SOURCES: {', '.join(sources)}")
    print(f"VALIDATION: [{result['status']}] {result['reason']}")
    print("=" * 60)

if __name__ == "__main__":
    main()