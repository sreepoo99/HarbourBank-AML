# HarbourBank-AML
# Harbour Bank AML Investigation Copilot

## Project objective

Build an evidence-grounded AML alert investigation copilot
for a fictional retail and business bank.

## Technology

- AWS S3
- AWS Glue
- Amazon Athena
- Python
- LangGraph
- Ollama
- Streamlit
- MCP

## Architecture

The project uses a Bronze, Silver and Gold medallion data foundation.

The agentic workflow gathers evidence, analyses AML alerts,
recommends a disposition and drafts traceable SAR narratives.

All write actions require investigator approval.

## Local setup

1. Create and activate a Python virtual environment.
2. Install dependencies using `pip install -r requirements.txt`.
3. Install and start Ollama.
4. Set the OLLAMA_MODEL environment variable.
5. Run the local Ollama connectivity test.

## Testing

Run:

```bash
python -m pytest tests -q
python -m ruff check .
```

## Safety

This application is for AML investigation support.
It does not autonomously close alerts or submit SARs.
