def build_prompt(text: str, domain: str) -> str:
    return f"""
OBJETIVO:
Extraer información estructurada de un texto dentro del dominio "{domain}".

REGLAS IMPORTANTES:
1. NO inventes datos.
2. Si faltan datos importantes para entender o ejecutar acciones, debes marcar:
   - "needs_clarification": true
   - "clarifying_questions": al menos 2 preguntas concretas
3. Si el texto es suficientemente claro:
   - "needs_clarification": false
   - "clarifying_questions": []
4. "summary" debe tener máximo 60 palabras.
5. "entities" solo puede usar tipos:
   PERSON, ORG, DATE, LOCATION, OTHER
6. "actions" solo debe incluir acciones explícitas o claramente inferibles del texto.
   Si no hay acciones explícitas, devuelve [].
7. "confidence" debe estar entre 0 y 1.
8. Devuelve ÚNICAMENTE un objeto JSON válido que cumpla exactamente el contrato.

CRITERIO PARA PEDIR ACLARACIÓN:
Marca needs_clarification=true cuando falten datos clave como:
- fecha u hora exacta
- lugar
- responsable
- objetivo específico
- cualquier dato sin el cual el texto queda ambiguo

TEXTO:
{text}
""".strip()