"""Alice - Main AI Assistant Interface"""

from core.nlp_engine import NLPEngine
from core.intent_classifier import IntentClassifier
from core.entity_extractor import EntityExtractor
from memory.conversation_store import ConversationStore
from memory.user_context import UserContext
from tasks.task_executor import TaskExecutor
from voice.text_to_speech import TextToSpeech
from datetime import datetime

class Alice:
    """Main Alice AI Assistant"""
    
    def __init__(self):
        """Initialize Alice"""
        print("Initializing Alice...")
        
        self.nlp_engine = NLPEngine()
        self.intent_classifier = IntentClassifier()
        self.entity_extractor = EntityExtractor()
        self.conversation = ConversationStore()
        self.user_context = UserContext()
        self.task_executor = TaskExecutor()
        self.tts = TextToSpeech()
        
        self._register_default_tasks()
        
        print("Alice initialized successfully!")
    
    def _register_default_tasks(self):
        """Register built-in tasks"""
        self.task_executor.register_task("time", self._get_time)
        self.task_executor.register_task("date", self._get_date)
        self.task_executor.register_task("weather", self._get_weather)
        self.task_executor.register_task("help", self._get_help)
    
    def process_input(self, user_input: str) -> str:
        """Main processing pipeline"""
        intent, confidence = self.intent_classifier.classify(user_input)
        entities = self.entity_extractor.extract(user_input)
        entity_dicts = [{"text": e.text, "type": e.entity_type} for e in entities]
        
        self.conversation.add_message("user", user_input, intent, entity_dicts)
        response = self._handle_intent(intent, user_input)
        self.conversation.add_message("assistant", response)
        
        return response
    
    def _handle_intent(self, intent: str, user_input: str) -> str:
        """Handle different intents"""
        intent_handlers = {
            "greeting": self._handle_greeting,
            "farewell": self._handle_farewell,
            "help": self._handle_help_intent,
            "task": self._handle_task,
            "query": self._handle_query,
            "settings": self._handle_settings,
            "thanks": self._handle_thanks,
            "affirmative": self._handle_affirmative,
            "negative": self._handle_negative,
        }
        
        handler = intent_handlers.get(intent, self._handle_unknown)
        return handler(user_input)
    
    def _handle_greeting(self, user_input: str) -> str:
        """Handle greeting"""
        greetings = [
            "Hello! I'm Alice, your AI assistant. How can I help?",
            "Hi there! What can I do for you today?",
            "Greetings! I'm ready to assist you.",
            "Hello! Nice to meet you. How may I help?"
        ]
        import random
        return random.choice(greetings)
    
    def _handle_farewell(self, user_input: str) -> str:
        """Handle farewell"""
        farewells = [
            "Goodbye! Have a great day!",
            "See you later! Take care!",
            "Farewell! Thanks for chatting with me!",
            "Bye! Feel free to come back anytime!"
        ]
        import random
        return random.choice(farewells)
    
    def _handle_help_intent(self, user_input: str) -> str:
        """Handle help requests"""
        return (
            "I can help you with various tasks! Here's what I can do:\n"
            "- Answer questions and provide information\n"
            "- Tell you the current time and date\n"
            "- Execute registered tasks\n"
            "- Remember our conversation\n"
            "- Analyze text and extract information\n"
            "What would you like to know more about?"
        )
    
    def _handle_task(self, user_input: str) -> str:
        """Handle task execution"""
        return "I can execute tasks for you. What task would you like me to perform?"
    
    def _handle_query(self, user_input: str) -> str:
        """Handle queries"""
        if "time" in user_input.lower():
            return f"The current time is: {self._get_time()}"
        elif "date" in user_input.lower():
            return f"Today's date is: {self._get_date()}"
        else:
            return f"That's an interesting question: '{user_input}'. I'm analyzing this..."
    
    def _handle_settings(self, user_input: str) -> str:
        """Handle settings"""
        return "You can configure my settings. What would you like to adjust?"
    
    def _handle_thanks(self, user_input: str) -> str:
        """Handle gratitude"""
        thanks = [
            "You're welcome! Happy to help!",
            "My pleasure! Glad I could assist!",
            "Thanks for using me! Always here to help!"
        ]
        import random
        return random.choice(thanks)
    
    def _handle_affirmative(self, user_input: str) -> str:
        """Handle affirmative responses"""
        return "Great! How can I assist you further?"
    
    def _handle_negative(self, user_input: str) -> str:
        """Handle negative responses"""
        return "No problem! Is there something else I can help with?"
    
    def _handle_unknown(self, user_input: str) -> str:
        """Handle unknown intents"""
        return (
            "I'm not entirely sure what you mean. Could you please rephrase that? "
            "Or type 'help' to see what I can do."
        )
    
    def _get_time(self) -> str:
        """Get current time"""
        return datetime.now().strftime("%H:%M:%S")
    
    def _get_date(self) -> str:
        """Get current date"""
        return datetime.now().strftime("%A, %B %d, %Y")
    
    def _get_weather(self) -> str:
        """Get weather (placeholder)"""
        return "Weather information is not available at the moment."
    
    def _get_help(self) -> str:
        """Get help message"""
        return (
            "Available commands:\n"
            "- 'help': Show this help message\n"
            "- 'time': Get current time\n"
            "- 'date': Get current date\n"
            "- 'quit' or 'exit': Exit the program\n"
            "- Any natural language question or command"
        )
    
    def run_interactive(self):
        """Run Alice in interactive mode"""
        print("\n" + "="*60)
        print("Alice AI ASSISTANT - Interactive Mode")
        print("="*60)
        print("Type 'quit' or 'exit' to close")
        print("Type 'help' for available commands")
        print("Type 'save' to save conversation")
        print("="*60 + "\n")
        
        while True:
            try:
                user_input = input("\nYou: ").strip()
                
                if not user_input:
                    continue
                
                if user_input.lower() in ["exit", "quit"]:
                    print("\nAlice: Shutting down. Goodbye!")
                    break
                
                if user_input.lower() == "save":
                    self.conversation.save()
                    print("Alice: Conversation saved to conversations.json")
                    continue
                
                if user_input.lower() == "clear":
                    self.conversation.clear()
                    print("Alice: Conversation history cleared")
                    continue
                
                response = self.process_input(user_input)
                print(f"\nAlice: {response}")
                
            except KeyboardInterrupt:
                print("\n\nAlice: Interrupted. Shutting down.")
                break
            except Exception as e:
                print(f"\nAlice: Error - {str(e)}")

def main():
    """Main entry point"""
    alice = Alice()
    alice.run_interactive()

if __name__ == "__main__":
    main()