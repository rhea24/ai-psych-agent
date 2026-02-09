from agents.base_agent import BaseAgent
from config import Config
from typing import List, Dict

class ReflectionAgent(BaseAgent):
    """Agent specialized in helping users gain insights and perspective."""

    def __init__(self):
        super().__init__(
            system_prompt=Config.REFLECTION_SYSTEM_PROMPT,
            agent_name="Reflection"
        )

    def generate_reflection(self, user_message: str,
                          conversation_context: str = None,
                          memory_patterns: List[str] = None) -> str:

        prompt = f"""User's current message: "{user_message}"

{f'Recent conversation context: {conversation_context}' if conversation_context else ''}

{f'Observed patterns from past conversations: {memory_patterns}' if memory_patterns else ''}

Generate ONE thoughtful reflection or question that could help the user:
- See their situation from a new angle
- Recognize patterns in their thinking
- Consider alternative perspectives
- Discover something about themselves

Be gentle, curious, and non-judgmental. Keep it brief (1-2 sentences)."""

        messages = [self.create_message("user", prompt)]
        return self.generate_response(messages, max_tokens=300)

    def identify_patterns(self, memories: List[Dict]) -> List[str]:

        if not memories or len(memories) < 2:
            return []

        memory_text = "\n\n".join([m['content'] for m in memories[:5]])

        prompt = f"""Based on these conversation excerpts, identify 2-3 patterns or recurring themes:

{memory_text}

List only the patterns, one per line, briefly stated."""

        messages = [self.create_message("user", prompt)]
        response = self.generate_response(messages, max_tokens=300)

        # Split into list
        patterns = [p.strip() for p in response.split('\n') if p.strip() and not p.strip().startswith('#')]
        return patterns[:3]
