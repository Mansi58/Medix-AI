
from openai import OpenAI
from app.config import get_settings
from app.utils.logger import log_event

settings = get_settings()
client = OpenAI(api_key=settings.OPENAI_API_KEY)

class AIService:
    async def generate_clinical_summary(self, patient_data: dict) -> dict:
        prompt = f"""You are Medix AI, a clinical decision support assistant.
Do not give definitive diagnosis.

Patient data:
{patient_data}
"""

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "Medical decision support assistant"},
                {"role": "user", "content": prompt}
            ]
        )

        content = response.choices[0].message.content
        log_event("AI_RESPONSE", content)
        return {"response": content}

ai_service = AIService()
