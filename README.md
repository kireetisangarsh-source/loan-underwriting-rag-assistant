# Loan Underwriting RAG Assistant — foundational portfolio project

Independent demonstration using synthetic loan records and illustrative policies. Not an employer deployment or automated lending decision system.

## Architecture

Streamlit → paragraph chunks → OpenAI embeddings → cosine similarity (top 3) → OpenAI chat completion → source ID validation. Application lookup and KPI dashboards are separate from policy Q&A. No hybrid retrieval, query caching, agent orchestration, FastAPI or Docker infrastructure in this version.

## Run locally

Use Python 3.11, install requirements with `pip install -r requirements.txt`, copy .env.example to .env, and configure OPENAI_API_KEY privately. Run `streamlit run app.py`. Never commit keys. Use synthetic data only. API requests incur charges. Do not host publicly without appropriate access controls.

## Tests

Run `python -m unittest discover -s tests -v`. CI tests mock provider calls. The optional manual Live LLM smoke test uses the repository OPENAI_API_KEY secret to check real embeddings and generation. Source ID validation is not proof of answer accuracy. Human review is required for decisions.

Advanced implementations remain available in Git history; this version intentionally emphasizes foundational RAG and loan analytics.
