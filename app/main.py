from fastapi import FastAPI, HTTPException
from app.models import ExtractRequest, ExtractResponse
from app.llm import extract_structured_info

app = FastAPI(
    title="Extraccion API",
    version="1.0.0",
    description="Microservicio para extraer información estructurada desde texto"
)


@app.post("/extract", response_model=ExtractResponse)
def extract_endpoint(payload: ExtractRequest) -> ExtractResponse:
    try:
        result = extract_structured_info(
            text=payload.text,
            domain=payload.domain
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))