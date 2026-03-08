import json
import os
from openai import OpenAI
from dotenv import load_dotenv

from app.models import ExtractResponse
from app.prompt import build_prompt

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-20b")

client = OpenAI(
    api_key=GROQ_API_KEY,
    base_url="https://api.groq.com/openai/v1",
)

EXTRACT_SCHEMA = {
    "name": "extract_response",
    "schema": {
        "type": "object",
        "additionalProperties": False,
        "properties": {
            "summary": {"type": "string"},
            "entities": {
                "type": "array",
                "items": {
                    "type": "object",
                    "additionalProperties": False,
                    "properties": {
                        "name": {"type": "string"},
                        "type": {
                            "type": "string",
                            "enum": ["PERSON", "ORG", "DATE", "LOCATION", "OTHER"]
                        }
                    },
                    "required": ["name", "type"]
                }
            },
            "actions": {
                "type": "array",
                "items": {"type": "string"}
            },
            "confidence": {
                "type": "number",
                "minimum": 0,
                "maximum": 1
            },
            "needs_clarification": {"type": "boolean"},
            "clarifying_questions": {
                "type": "array",
                "items": {"type": "string"}
            }
        },
        "required": [
            "summary",
            "entities",
            "actions",
            "confidence",
            "needs_clarification",
            "clarifying_questions"
        ]
    }
}


def extract_structured_info(text: str, domain: str) -> ExtractResponse:
    prompt = build_prompt(text=text, domain=domain)

    response = client.chat.completions.create(
        model=GROQ_MODEL,
        temperature=0,
        messages=[
            {
                "role": "system",
                "content": "Eres un extractor de información. Responde solo JSON válido."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        response_format={
            "type": "json_schema",
            "json_schema": EXTRACT_SCHEMA
        }
    )

    content = response.choices[0].message.content
    data = json.loads(content)

    result = ExtractResponse.model_validate(data)

    word_count = len(result.summary.split())
    if word_count > 60:
        raise ValueError(f"El resumen excede 60 palabras: {word_count}")

    return result