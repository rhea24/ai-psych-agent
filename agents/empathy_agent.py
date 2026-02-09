from agents.base_agent import BaseAgent
from config import Config
from typing import Dict

class EmpathyAgent(BaseAgent):
    """Agent specialized in emotional understanding and empathy."""

    def __init__(self):
        super().__init__(
            system_prompt=Config.EMPATHY_SYSTEM_PROMPT,
            agent_name="Empathy"
        )

    def analyze_emotion(self, user_message: str, context: str = None) -> Dict[str, any]:
        analysis_prompt = f"""Analyze the emotional content of this message:

User message: "{user_message}"

{f'Context: {context}' if context else ''}

Provide a brief analysis in this format:
- Primary emotion: [emotion]
- Intensity (1-10): [number]
- Emotional needs: [what they need]
- Response guidance: [how to respond empathetically]

Be concise but insightful."""

        messages = [self.create_message("user", analysis_prompt)]
        analysis = self.generate_response(messages, max_tokens=500)

        return {
            "raw_analysis": analysis,
            "analyzed": True
        }