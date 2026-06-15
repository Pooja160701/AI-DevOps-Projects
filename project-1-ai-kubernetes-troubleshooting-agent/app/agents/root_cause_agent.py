from app.services.llm_service import llm
import time


def analyze_with_ai(
    pod_reason,
    logs,
    events,
    deployments,
    services,
):

    prompt = f"""
You are a senior Kubernetes SRE.

Analyze the following Kubernetes failure.

POD REASON:
{pod_reason}

LOGS:
{logs}

EVENTS:
{events}

DEPLOYMENTS:
{deployments}

SERVICES:
{services}

Return ONLY valid JSON:

{{
    "root_cause": "",
    "confidence": 0,
    "recommendation": "",
    "prevention": ""
}}
"""

    print("CALLING GPT")

    start = time.time()

    response = llm.invoke(prompt)

    end = time.time()

    print(f"GPT TOOK {end-start:.2f} seconds")

    return response.content