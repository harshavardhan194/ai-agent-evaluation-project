import os
from deepeval.models import OpenAIModel


class GeminiJudge(OpenAIModel):
    """Judge using Gemini via its OpenAI-compatible endpoint.

    deepeval doesn't know Gemini model names so supports_json_mode()
    returns None. Forcing it on ensures the judge always gets valid JSON.
    """

    def supports_json_mode(self) -> bool:
        return True


eval_model = GeminiJudge(
    model="gemini-flash-lite-latest",
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url=os.getenv("OPENAI_BASE_URL", "https://generativelanguage.googleapis.com/v1beta/openai"),
    generation_kwargs={"max_tokens": 2000},
)
