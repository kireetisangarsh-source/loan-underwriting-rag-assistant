import os
from src.rag_pipeline import get_rag_answer

def main():
    if not os.getenv("OPENAI_API_KEY"):
        raise SystemExit("Set the repository OPENAI_API_KEY secret first.")
    result = get_rag_answer("What factors must be reviewed for a loan application?")
    assert result.mode == "llm" and result.sources and result.text
    print("Live semantic RAG smoke test passed")
    print("Validated source IDs:", ", ".join(result.sources))

if __name__ == "__main__":
    main()
