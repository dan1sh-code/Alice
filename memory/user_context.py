"""User context and preferences management"""

from typing import Dict, Any
import json

class UserContext:
    """Manage user-specific context and preferences"""
    
    def __init__(self, user_id: str = "default"):
        """Initialize user context"""
        self.user_id = user_id
        self.preferences: Dict[str, Any] = {
            "language": "en",
            "timezone": "UTC",
            "name": "User",
            "interests": [],
            "theme": "light"
        }
        self.state: Dict[str, Any] = {}
    
    def set_preference(self, key: str, value: Any):
        """Set user preference"""
        self.preferences[key] = value
    
    def get_preference(self, key: str, default: Any = None) -> Any:
        """Get user preference"""
        return self.preferences.get(key, default)
    
    def set_state(self, key: str, value: Any):
        """Set user state variable"""
        self.state[key] = value
    
    def get_state(self, key: str, default: Any = None) -> Any:
        """Get user state variable"""
        return self.state.get(key, default)
    
    def save(self, filename: str = "user_context.json") -> bool:
        """Save user context to file"""
        try:
            data = {
                "user_id": self.user_id,
                "preferences": self.preferences,
                "state": self.state
            }
            with open(filename, 'w') as f:
                json.dump(data, f, indent=2)
            return True
        except Exception as e:
            print(f"Error saving context: {e}")
            return False
    
    def load(self, filename: str = "user_context.json") -> bool:
        """Load user context from file"""
        try:
            with open(filename, 'r') as f:
                data = json.load(f)
            
            self.user_id = data.get("user_id", "default")
            self.preferences = data.get("preferences", {})
            self.state = data.get("state", {})
            return True
        except Exception as e:
            print(f"Error loading context: {e}")
            return False