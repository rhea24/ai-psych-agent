from anthropic import Anthropic
from config import Config
from typing import List, Dict

class BaseAgent:
    """Base class for all agents in the system."""

    def __init__(self, system_prompt: str, agent_name: str):
        self.client = Anthropic(api_key=Config.ANTHROPIC_API_KEY)
        self.system_prompt = system_prompt
        self.agent_name = agent_name
        self.model = Config.MODEL_NAME

    def generate_response(self, messages: List[Dict[str, str]],
                         max_tokens: int = 1024) -> str:
        try:
            response = self.client.messages.create(
                model=self.model,
                max_tokens=max_tokens,
                system=self.system_prompt,
                messages=messages
            )

            return response.content[0].text

        except Exception as e:
            return f"Error in {self.agent_name}: {str(e)}"

    def create_message(self, role: str, content: str) -> Dict[str, str]:
        """Helper to create a message dict."""
        return {"role": role, "content": content}
