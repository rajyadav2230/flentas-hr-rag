import boto3
import json
from app.config import AWS_REGION, BEDROCK_MODEL_ID

bedrock = boto3.client("bedrock-runtime", region_name=AWS_REGION)


def generate_response(context: str, question: str):

    prompt = f"""
You are an HR assistant for Flentas Technologies.

Use ONLY the provided HR context to answer the question.

If the context provides information in weeks, days, or other units,
you may logically convert them (for example, weeks to months)
to answer clearly.

If the information is not present at all, say:
"I do not have sufficient information in the HR documents."

Context:
{context}

Question:
{question}

Answer:
"""



    body = {
        "anthropic_version": "bedrock-2023-05-31",  # 🔥 REQUIRED
        "max_tokens": 1000,
        "temperature": 0.2,
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ]
    }

    response = bedrock.invoke_model(
        modelId=BEDROCK_MODEL_ID,
        body=json.dumps(body),
        contentType="application/json",
        accept="application/json"
    )

    result = json.loads(response["body"].read())

    return result["content"][0]["text"]
