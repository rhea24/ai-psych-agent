from typing import List, Dict, Tuple
from agents.companion_agent import CompanionAgent
from agents.empathy_agent import EmpathyAgent
from agents.reflection_agent import ReflectionAgent
from memory_manager import MemoryManager
from safety_guard import SafetyGuard
from colorama import Fore, Style

class CompanionOrchestrator:

    def __init__(self):
        self.companion = CompanionAgent()
        self.empathy = EmpathyAgent()
        self.reflection = ReflectionAgent()

        self.memory = MemoryManager()
        self.safety = SafetyGuard()

        self.conversation_history: List[Dict[str, str]] = []
        self.turn_count = 0

        print(f"{Fore.GREEN}✓ Companion system initialized{Style.RESET_ALL}")

        user_profile = self.memory.get_user_profile()
        if user_profile['status'] == 'returning_user':
            print(f"{Fore.CYAN}Welcome back! We've had {user_profile['interaction_count']} conversations together.{Style.RESET_ALL}")

    def process_message(self, user_message: str) -> str:
        self.turn_count += 1

        # Step 1: Safety Check
        risk_level, should_intervene, safety_details = self.safety.analyze_message(user_message)

        if should_intervene:
            crisis_response = self.safety.get_crisis_response(risk_level)
            return crisis_response

        # Step 2: Emotional Analysis
        emotional_context = self.empathy.analyze_emotion(
            user_message,
            context=self._get_recent_context_summary()
        )

        # Step 3: Retrieve Relevant Memories
        relevant_memories = self.memory.retrieve_relevant_memories(user_message, n_results=3)
        memory_context = self.memory.format_memories_for_context(relevant_memories)

        # Step 4: Generate Main Response
        response = self.companion.respond(
            user_message=user_message,
            conversation_history=self.conversation_history[-6:],
            memory_context=memory_context if relevant_memories else None,
            empathy_insights=emotional_context.get('raw_analysis')
        )

        # Step 5: Optionally Add Reflection (every 3 ish turns)
        if self.turn_count % 3 == 0 and len(relevant_memories) >= 2:
            patterns = self.reflection.identify_patterns(relevant_memories)
            if patterns:
                reflection = self.reflection.generate_reflection(
                    user_message,
                    conversation_context=self._get_recent_context_summary(),
                    memory_patterns=patterns
                )
                response += f"\n\n A thought: {reflection}"

        # Step 6: Store in Memory
        self.memory.store_interaction(
            user_message=user_message,
            assistant_response=response,
            emotional_context=emotional_context,
            topics=self._extract_topics(user_message)
        )

        # Update conversation history
        self.conversation_history.append({"role": "user", "content": user_message})
        self.conversation_history.append({"role": "assistant", "content": response})

        if len(self.conversation_history) > 20:
            self.conversation_history = self.conversation_history[-20:]

        return response

    def _get_recent_context_summary(self) -> str:
        if len(self.conversation_history) < 2:
            return ""

        recent = self.conversation_history[-4:]
        summary = " | ".join([f"{m['role']}: {m['content'][:50]}..." for m in recent])
        return summary

    def _extract_topics(self, message: str) -> List[str]:
        """Simple topic extraction (could be enhanced with NLP)."""
        # Simple keyword-based topic extraction
        topics = []

        topic_keywords = {
            "work": ["work", "job", "career", "boss", "colleague"],
            "relationships": ["relationship", "partner", "friend", "family", "love"],
            "anxiety": ["anxiety", "anxious", "worry", "nervous", "stress"],
            "depression": ["depression", "sad", "hopeless", "empty"],
            "loneliness": ["lonely", "alone", "isolated", "nobody"],
            "self_esteem": ["confidence", "self-worth", "insecure", "not good enough"]
        }

        message_lower = message.lower()
        for topic, keywords in topic_keywords.items():
            if any(keyword in message_lower for keyword in keywords):
                topics.append(topic)

        return topics