# DevFest Bujumbura 2026: Scalable AI Agents on Cloud Run

Deploy a production-ready, keyless **Gemini 2.5** tool-calling AI agent on **Google Cloud Run** in a single command.

## Architecture Highlights
- **Stateless:** FastAPI + Google GenAI SDK (`google-genai`)
- **Keyless:** Uses Cloud Run attached Service Account IAM (`roles/aiplatform.user`) on Vertex AI
- **Bounded:** Configured with `--max-instances 5`, `--concurrency 20`, and `--timeout 300`

## Quickstart (One-Command Deploy)

```bash
gcloud run deploy devfest-ai-agent \
  --source . \
  --region europe-west1 \
  --allow-unauthenticated \
  --cpu-boost \
  --concurrency 20 \
  --timeout 300 \
  --max-instances 5 \
  --set-env-vars GOOGLE_CLOUD_PROJECT=YOUR_PROJECT_ID,GOOGLE_CLOUD_LOCATION=us-central1
