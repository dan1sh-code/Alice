"""Conversation history and storage"""

from datetime import datetime
from typing import List, Optional
from dataclasses import dataclass, asdict
import json

@dataclass
class Message:
    """Represents a conversation message"""
    timestamp: str
    sender: str
    content: str
    intent: str = ""
    entities: Optional[List[dict]] = None

class ConversationStore:
    """Store and manage conversation history"""
    
    def __init__(self, max_memory: int = 100):
        """Initialize conversation store"""
        self.conversations: List[Message] = []
        self.max_memory = max_memory
    
    def add_message(self, sender: str, content: str, intent: str = "", entities: Optional[List] = None):
        """Add message to conversation history"""
        message = Message(
            timestamp=datetime.now().isoformat(),
            sender=sender,
            content=content,
            intent=intent,
            entities=entities or []
        )
        self.conversations.append(message)
        
        if len(self.conversations) > self.max_memory:
            self.conversations.pop(0)
    
    def get_last_n_messages(self, n: int = 5) -> List[Message]:
        """Get last N messages"""
        return self.conversations[-n:] if len(self.conversations) > 0 else []
    
    def get_context(self, last_n: int = 5) -> str:
        """Get recent conversation context as formatted string"""
        recent = self.get_last_n_messages(last_n)
        
        if not recent:
            return "No conversation history"
        
        return "\n".join([
            f"{msg.sender.title()}: {msg.content}" 
            for msg in recent
        ])
    
    def get_user_messages(self) -> List[str]:
        """Get all user messages"""
        return [msg.content for msg in self.conversations if msg.sender == "user"]
    
    def get_assistant_messages(self) -> List[str]:
        """Get all assistant messages"""
        return [msg.content for msg in self.conversations if msg.sender == "assistant"]
    
    def clear(self):
        """Clear conversation history"""
        self.conversations = []
    
    def get_summary(self) -> dict:
        """Get conversation summary"""
        return {
            "total_messages": len(self.conversations),
            "user_messages": len([m for m in self.conversations if m.sender == "user"]),
            "assistant_messages": len([m for m in self.conversations if m.sender == "assistant"]),
            "intents": list(set([m.intent for m in self.conversations if m.intent]))
        }
    
    def save(self, filename: str = "conversations.json") -> bool:
        """Save conversation to JSON file"""
        try:
            data = [asdict(msg) for msg in self.conversations]
            with open(filename, 'w') as f:
                json.dump(data, f, indent=2)
            return True
        except Exception as e:
            print(f"Error saving conversation: {e}")
            return False
    
    def load(self, filename: str = "conversations.json") -> bool:
        """Load conversation from JSON file"""
        try:
            with open(filename, 'r') as f:
                data = json.load(f)
            
            self.conversations = [Message(**msg) for msg in data]
            return True
        except Exception as e:
            print(f"Error loading conversation: {e}")
            return False