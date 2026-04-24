# A2A Lab

## Setup

python -m venv .venv
source .venv/bin/activate
pip install fastapi uvicorn httpx pydantic google-cloud-aiplatform
pip install "google-cloud-aiplatform[agent_engines]"
pip install google-auth requests

## Run the Server Locally

cd server
uvicorn main:app --reload --port 8000

cd client
python demo.py

## Deploy to Cloud Run

bash cloud/deploy_cloud_run.sh

Cloud URL:
https://echo-a2a-agent-d2ewh7hzkq-uc.a.run.app

## Deploy to Agent Engine

gsutil mb -l us-central1 gs://a2a-lab-alison-123-a2a-staging
python cloud/deploy_agent_engine.py
