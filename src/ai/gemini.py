#src/ai/gemini.py

import os
from google import genai
from .base import AIPlatform

class Gemini(AIPlatform):
    def __init__(self, api_key: str, system_prompt: str | None = None):
        self.system_prompt = system_prompt

        # Create GenAI client
        self.client = genai.Client(api_key=api_key)

        # Choose a valid model
        self.model_name = "gemini-2.5-flash"

    def chat(self, prompt: str) -> str:
        if self.system_prompt:
            prompt = f"{self.system_prompt}\n\n{prompt}"

        response = self.client.models.generate_content(
            model=self.model_name,
            contents=prompt,
        )

        return response.text
