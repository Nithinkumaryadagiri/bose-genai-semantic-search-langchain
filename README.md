# GenAI Semantic Search and Summarisation Service

LangChain-style retrieval pipeline, embeddings, semantic search, extractive summarisation, MLflow-style evaluation and Streamlit-ready service layer.

Synthetic-data learning project built to practise the job description skills. Not production or commercial experience.

## Architecture
Sources -> ingestion -> cleaning and quality tests -> modelled marts -> KPI layer -> dashboard or service -> monitoring and alerts.

## Run
```bash
python3 main.py
make test
```

## Industry design
| Layer | Purpose | Failure handling |
|---|---|---|
| Ingestion | Validate schema and completeness | Quarantine bad rows |
| Modelling | Governed KPI definitions | Version definitions |
| Serving | Dashboard or API output | Cache and fallback |
| Monitoring | Quality, drift and alert checks | Human review queue |

## Learning notes
Explain each function, KPI formula, privacy or quality check, and how this would scale with the named production tools.
