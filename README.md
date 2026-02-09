# AI Psychology Multi-Agent System

A personal AI companion designed to provide emotional support and combat loneliness, featuring agentic orchestration, semantic memory, and comprehensive safety guardrails.

## Disclaimer

**This is NOT a replacement for professional mental health care.**

- This AI companion is NOT a licensed therapist or medical professional
- It cannot diagnose mental health conditions
- It cannot provide medical advice or prescribe treatment
- It should not be used as the sole support during a mental health crisis

## Multi-Agent Architecture
- **Companion Agent**: Main conversational agent providing warm, empathetic support
- **Empathy Agent**: Analyzes emotional content and provides emotionally attuned responses
- **Reflection Agent**: Helps users gain insights and recognize patterns

## Architecture

```
main.py                 # Entry point and user interface
orchestrator.py         # Coordinates all agents and systems
├── agents/
│   ├── companion_agent.py    # Main conversational agent
│   ├── empathy_agent.py      # Emotional analysis and empathy
│   └── reflection_agent.py   # Insights and pattern recognition
├── memory_manager.py   # Semantic memory using ChromaDB
├── safety_guard.py     # Crisis detection and safety protocols
└── config.py          # Configuration and prompts
```

## Safety Features

The system implements multiple layers of safety:

1. **Keyword Detection**: Identifies crisis-related terms
2. **Pattern Matching**: Recognizes dangerous combinations of intent and harm
3. **Risk Scoring**: Calculates crisis severity
4. **Automatic Intervention**: Provides resources at appropriate risk levels
5. **Professional Referral**: Consistently recommends professional help when needed

## Memory

The companion uses ChromaDB for semantic memory:
- Stores conversations with metadata (timestamp, topics, emotional context)
- Retrieves relevant memories using semantic similarity
- Builds user profile over time
- Identifies patterns across conversations
