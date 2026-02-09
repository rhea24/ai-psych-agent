import chromadb
from chromadb.config import Settings
from datetime import datetime
from typing import List, Dict
import json
from config import Config

class MemoryManager:
    """Manages conversation memory using ChromaDB for semantic search."""

    def __init__(self):
        self.client = chromadb.PersistentClient(
            path=Config.MEMORY_PERSIST_DIR,
            settings=Settings(anonymized_telemetry=False)
        )

        # Get or create collection
        self.collection = self.client.get_or_create_collection(
            name=Config.MEMORY_COLLECTION_NAME,
            metadata={"description": "Conversation memories for AI companion"}
        )

        self.session_id = datetime.now().strftime("%Y%m%d_%H%M%S")

    def store_interaction(self, user_message: str, assistant_response: str,
                         emotional_context: Dict = None, topics: List[str] = None):

        timestamp = datetime.now().isoformat()

        memory_text = f"User said: {user_message}\nAssistant responded: {assistant_response}"

        metadata = {
            "timestamp": timestamp,
            "session_id": self.session_id,
            "user_message": user_message[:500],  # Limit length for metadata
            "topics": json.dumps(topics or []),
            "emotional_context": json.dumps(emotional_context or {})
        }

        doc_id = f"{self.session_id}_{timestamp}"

        # Store in ChromaDB
        self.collection.add(
            documents=[memory_text],
            metadatas=[metadata],
            ids=[doc_id]
        )

    def retrieve_relevant_memories(self, query: str, n_results: int = None) -> List[Dict]:
        """Retrieve relevant memories based on semantic similarity."""

        if n_results is None:
            n_results = Config.MAX_MEMORY_RESULTS

        if self.collection.count() == 0:
            return []

        # Query for similar memories
        results = self.collection.query(
            query_texts=[query],
            n_results=min(n_results, self.collection.count())
        )

        memories = []
        if results['documents'] and len(results['documents'][0]) > 0:
            for i, doc in enumerate(results['documents'][0]):
                memory = {
                    "content": doc,
                    "metadata": results['metadatas'][0][i],
                    "distance": results['distances'][0][i] if 'distances' in results else None
                }
                memories.append(memory)

        return memories

    def get_recent_context(self, n: int = 3) -> List[Dict]:
        """Get the n most recent interactions."""

        if self.collection.count() == 0:
            return []

        # Get all items and sort by timestamp
        all_items = self.collection.get()

        if not all_items['documents']:
            return []

        # Combine and sort by timestamp
        items = []
        for i in range(len(all_items['documents'])):
            items.append({
                "content": all_items['documents'][i],
                "metadata": all_items['metadatas'][i]
            })

        # Sort by timestamp (most recent first)
        items.sort(key=lambda x: x['metadata']['timestamp'], reverse=True)

        return items[:n]

    def format_memories_for_context(self, memories: List[Dict]) -> str:
        if not memories:
            return "No previous conversation history."

        formatted = "Previous conversation context:\n\n"

        for i, memory in enumerate(memories, 1):
            content = memory['content']
            timestamp = memory['metadata'].get('timestamp', 'Unknown time')
            formatted += f"Memory {i} (from {timestamp}):\n{content}\n\n"

        return formatted

    def get_user_profile(self) -> Dict:
        all_items = self.collection.get()

        if not all_items['documents']:
            return {"status": "new_user", "interaction_count": 0}

        all_topics = []
        for metadata in all_items['metadatas']:
            topics = json.loads(metadata.get('topics', '[]'))
            all_topics.extend(topics)

        topic_freq = {}
        for topic in all_topics:
            topic_freq[topic] = topic_freq.get(topic, 0) + 1

        return {
            "status": "returning_user",
            "interaction_count": len(all_items['documents']),
            "common_topics": sorted(topic_freq.items(), key=lambda x: x[1], reverse=True)[:5],
            "first_interaction": min(m.get('timestamp', '') for m in all_items['metadatas']),
            "last_interaction": max(m.get('timestamp', '') for m in all_items['metadatas'])
        }
