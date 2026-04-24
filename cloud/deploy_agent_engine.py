import vertexai
from vertexai.preview import reasoning_engines
import sys, os

PROJECT_ID = 'a2a-lab-alison-123'
REGION = 'us-central1'
STAGING = f'gs://{PROJECT_ID}-a2a-staging'
SERVER_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'server'))

# Add server/ to path so imports resolve
sys.path.insert(0, SERVER_DIR)
from agent_engine_wrapper import EchoAgent

vertexai.init(project=PROJECT_ID, location=REGION, staging_bucket=STAGING)

# Package and deploy
remote_agent = reasoning_engines.ReasoningEngine.create(
    EchoAgent(),
    requirements=[
        'fastapi==0.111.0',
        'uvicorn==0.29.0',
        'pydantic==2.7.0',
    ],
    extra_packages=[SERVER_DIR],
    display_name='Echo A2A Agent',
    description='A2A Lab — Echo Agent on Agent Engine',
    gcs_dir_name="staging",
)

print('Deployed! Resource name:', remote_agent.resource_name)
print('Engine ID:', remote_agent.resource_name.split('/')[-1])