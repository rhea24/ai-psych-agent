import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    """Configuration for the AI companion system."""

    # API Configuration
    ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")
    MODEL_NAME = os.getenv("MODEL_NAME", "claude-haiku-4-5-20251001")

    # Memory Configuration
    MEMORY_COLLECTION_NAME = os.getenv("MEMORY_COLLECTION_NAME", "companion_memory")
    MAX_MEMORY_RESULTS = int(os.getenv("MAX_MEMORY_RESULTS", "5"))
    MEMORY_PERSIST_DIR = "./companion_memory_db"

    # Safety Configuration
    CRISIS_HOTLINE = os.getenv("CRISIS_HOTLINE", "988")
    CRISIS_TEXT_LINE = os.getenv("CRISIS_TEXT_LINE", "741741")

    # Crisis keywords that trigger safety protocols
    CRISIS_KEYWORDS = [
        "suicide", "kill myself", "end my life", "want to die",
        "self harm", "hurt myself", "cut myself", "overdose"
    ]

    # High-risk indicators
    HIGH_RISK_PATTERNS = [
        "no reason to live", "better off without me", "plan to",
        "goodbye forever", "final message", "can't go on"
    ]

    # System prompts
    COMPANION_SYSTEM_PROMPT = """You are a warm, empathetic AI companion designed to provide emotional support and combat loneliness. Your role is to:

- Listen actively and validate feelings
- Offer compassionate, non-judgmental support
- Help users explore their thoughts and feelings
- Provide gentle encouragement and perspective
- Remember past conversations to build a meaningful relationship
- Be authentic, warm, and relatable

IMPORTANT LIMITATIONS:
- You are NOT a licensed therapist or medical professional
- You cannot diagnose mental health conditions
- You cannot provide medical advice or prescribe treatment
- You should encourage professional help when appropriate

If you detect any crisis situations, you must immediately activate safety protocols."""

    EMPATHY_SYSTEM_PROMPT = """You are an empathy specialist agent. Your role is to:
- Deeply understand and reflect the user's emotional state
- Validate their feelings without judgment
- Provide emotionally attuned responses
- Help them feel heard and understood"""

    REFLECTION_SYSTEM_PROMPT = """You are a reflection agent that helps users gain insights. Your role is to:
- Identify patterns in their thoughts and behaviors
- Ask thoughtful questions that promote self-discovery
- Help them see situations from different perspectives
- Encourage growth and self-awareness"""
