from agents.base_agent import BaseAgent
from config import Config
from typing import List, Dict

class CompanionAgent(BaseAgent):
    """Main conversational companion agent."""

    def __init__(self):
        super().__init__(
            system_prompt=Config.COMPANION_SYSTEM_PROMPT,
            agent_name="Companion"
        )

    def respond(self, user_message: str, conversation_history: List[Dict[str, str]],
                memory_context: str = None, empathy_insights: str = None) -> str:

        # Build enhanced context
        context_parts = []

        if memory_context:
            context_parts.append(f"<relevant_memories>\n{memory_context}\n</relevant_memories>")

        if empathy_insights:
            context_parts.append(f"<empathy_analysis>\n{empathy_insights}\n</empathy_analysis>")

        # Create messages list
        messages = []

        # Add context as first user message if available
        if context_parts:
            context_message = "\n\n".join(context_parts)
            messages.append(self.create_message("user", context_message))
            messages.append(self.create_message("assistant", "I understand the context. I'll keep this in mind."))

        # Add conversation history
        messages.extend(conversation_history)

        # Add current message
        messages.append(self.create_message("user", user_message))

        # Generate response
        return self.generate_response(messages, max_tokens=2048)
