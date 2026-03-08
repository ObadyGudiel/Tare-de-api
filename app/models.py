from enum import Enum
from typing import List
from pydantic import BaseModel, Field, model_validator


class EntityType(str, Enum):
    PERSON = "PERSON"
    ORG = "ORG"
    DATE = "DATE"
    LOCATION = "LOCATION"
    OTHER = "OTHER"


class ExtractRequest(BaseModel):
    text: str = Field(..., min_length=1, description="Texto a analizar")
    domain: str = Field(..., min_length=1, description="Contexto del texto")


class Entity(BaseModel):
    name: str = Field(..., min_length=1)
    type: EntityType


class ExtractResponse(BaseModel):
    summary: str = Field(..., min_length=1, description="Resumen en máximo 60 palabras")
    entities: List[Entity]
    actions: List[str]
    confidence: float = Field(..., ge=0.0, le=1.0)
    needs_clarification: bool
    clarifying_questions: List[str]

    @model_validator(mode="after")
    def validate_clarification_logic(self):
        if self.needs_clarification:
            if len(self.clarifying_questions) < 2:
                raise ValueError(
                    "Si needs_clarification=true, clarifying_questions debe tener al menos 2 preguntas."
                )
        else:
            if self.clarifying_questions != []:
                raise ValueError(
                    "Si needs_clarification=false, clarifying_questions debe ser []."
                )
        return self