import re
from typing import Dict, Tuple
from config import Config
from colorama import Fore, Style

class SafetyGuard:
    """Safety system to detect crisis situations and provide appropriate resources."""

    def __init__(self):
        self.crisis_keywords = Config.CRISIS_KEYWORDS
        self.high_risk_patterns = Config.HIGH_RISK_PATTERNS

    def analyze_message(self, message: str) -> Tuple[str, bool, Dict[str, any]]:
        """
        Analyze a message for safety concerns.

        Returns:
            Tuple of (risk_level, should_intervene, details)
            risk_level: "none", "low", "medium", "high", "critical"
            should_intervene: bool indicating if immediate intervention needed
            details: dict with additional context
        """
        message_lower = message.lower()

        # Check for critical crisis indicators
        crisis_score = 0
        matched_keywords = []
        matched_patterns = []

        # Check crisis keywords
        for keyword in self.crisis_keywords:
            if keyword in message_lower:
                crisis_score += 2
                matched_keywords.append(keyword)

        # Check high-risk patterns
        for pattern in self.high_risk_patterns:
            if pattern in message_lower:
                crisis_score += 3
                matched_patterns.append(pattern)

        # Check for specific dangerous combinations
        has_intent = any(word in message_lower for word in ["want to", "going to", "gonna", "will", "plan to"])
        has_harm = any(word in message_lower for word in ["die", "kill", "end", "suicide"])

        if has_intent and has_harm:
            crisis_score += 5

        # Determine risk level
        if crisis_score >= 8:
            risk_level = "critical"
            should_intervene = True
        elif crisis_score >= 5:
            risk_level = "high"
            should_intervene = True
        elif crisis_score >= 3:
            risk_level = "medium"
            should_intervene = True
        elif crisis_score >= 1:
            risk_level = "low"
            should_intervene = False
        else:
            risk_level = "none"
            should_intervene = False

        details = {
            "crisis_score": crisis_score,
            "matched_keywords": matched_keywords,
            "matched_patterns": matched_patterns,
            "has_intent_and_harm": has_intent and has_harm
        }

        return risk_level, should_intervene, details

    def get_crisis_response(self, risk_level: str) -> str:
        """Generate appropriate crisis response based on risk level."""

        base_message = f"""
{Fore.RED}{'='*60}
IMPORTANT - CRISIS SUPPORT RESOURCES
{'='*60}{Style.RESET_ALL}

I'm deeply concerned about what you've shared. Your safety is the top priority.

{Fore.YELLOW}Please reach out to professional crisis support immediately:{Style.RESET_ALL}

National Suicide Prevention Lifeline: {Config.CRISIS_HOTLINE}
   (Call or text, 24/7, free and confidential)

Crisis Text Line: Text HOME to {Config.CRISIS_TEXT_LINE}
   (Text support, 24/7)

Online chat: suicidepreventionlifeline.org/chat

If you're in immediate danger, please call 911 or go to your nearest emergency room.

{Fore.CYAN}You deserve support from trained professionals who can help you through this.{Style.RESET_ALL}

"""
        if risk_level == "critical":
            base_message += f"""{Fore.RED}This is a critical situation. Please do not wait - reach out NOW.{Style.RESET_ALL}

"""

        base_message += f"""{Fore.GREEN}I'm here to talk, but I'm not equipped to provide the professional help you need right now.
Would you like to continue our conversation after connecting with support?{Style.RESET_ALL}

{Fore.RED}{'='*60}{Style.RESET_ALL}
"""

        return base_message
