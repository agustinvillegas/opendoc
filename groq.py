from groq import Groq
from base import BaseProvider
from config import SYSTEM_PROMPT

class Groqclient(BaseProvider):
    def __init__(self, api_key, model):
        super().__init__(api_key, model)
            
    def complete(self, messages):
        client = Groq(api_key=self.api_key)
        chat_completion = client.chat.completions.create(
            messages=messages,
            model=self.model,
        )
        return chat_completion.choices[0].message.content