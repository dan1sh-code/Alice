"""Intent classification module"""

from typing import Tuple, Dict, List

class IntentClassifier:
    """Classify user intents from natural language input"""
    
    def __init__(self):
        """Initialize intent classifier with intent keywords"""
        self.intents: Dict[str, List[str]] = {
            "greeting": [
                "hello", "hi", "hey", "greetings", "good morning",
                "good afternoon", "good evening", "howdy", "what's up"
            ],
            "farewell": [
                "bye", "goodbye", "see you", "exit", "quit",
                "farewell", "take care", "see you later", "bye bye"
            ],
            "help": [
                "help", "assist", "support", "guide", "how to",
                "explain", "tell me", "what is", "can you help"
            ],
            "task": [
                "do", "execute", "run", "perform", "create",
                "make", "build", "start", "begin"
            ],
            "query": [
                "what", "who", "where", "when", "how",
                "why", "which", "tell me", "ask", "question"
            ],
            "settings": [
                "configure", "settings", "preferences", "setup",
                "change", "modify", "adjust", "set"
            ],
            "thanks": [
                "thanks", "thank you", "appreciate", "thankyou",
                "gracias", "terima kasih"
            ],
            "affirmative": [
                "yes", "yeah", "ok", "okay", "sure", "confirm",
                "agreed", "certainly", "of course"
            ],
            "negative": [
                "no", "nope", "nah", "never", "not",
                "deny", "refuse", "negative"
            ]
        }
        
        self.default_intent = "unknown"
    
    def classify(self, text: str) -> Tuple[str, float]:
        """Classify user intent from text"""
        text_lower = text.lower()
        scores: Dict[str, int] = {}
        
        for intent, keywords in self.intents.items():
            score = sum(1 for keyword in keywords if keyword in text_lower)
            scores[intent] = score
        
        best_intent = max(scores, key=scores.get) if scores else self.default_intent
        max_score = scores.get(best_intent, 0)
        
        text_words = len(text_lower.split())
        confidence = min(max_score / max(text_words, 1), 1.0)
        
        if max_score == 0:
            return self.default_intent, 0.0
        
        return best_intent, round(confidence, 4)
    
    def get_intent_description(self, intent: str) -> str:
        """Get description of an intent"""
        descriptions = {
            "greeting": "User is greeting",
            "farewell": "User is saying goodbye",
            "help": "User is asking for help",
            "task": "User is requesting a task",
            "query": "User is asking a question",
            "settings": "User is configuring settings",
            "thanks": "User is expressing gratitude",
            "affirmative": "User is confirming",
            "negative": "User is denying",
            "unknown": "Intent is unclear"
        }
        return descriptions.get(intent, "Unknown intent")
    
    def add_intent(self, intent_name: str, keywords: List[str]):
        """Add custom intent"""
        if intent_name not in self.intents:
            self.intents[intent_name] = keywords
        else:
            self.intents[intent_name].extend(keywords)
    
    def list_intents(self) -> Dict[str, List[str]]:
        """Get all registered intents"""
        return self.intents.copy()