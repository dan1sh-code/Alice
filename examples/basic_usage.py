"""Basic usage examples for Alice"""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from main import Alice
from core.nlp_engine import NLPEngine
from core.intent_classifier import IntentClassifier
from core.entity_extractor import EntityExtractor
from memory.conversation_store import ConversationStore

def example_basic_chat():
    """Example 1: Basic chat interaction"""
    print("\n" + "="*60)
    print("Example 1: Basic Chat Interaction")
    print("="*60)
    
    alice = Alice()
    
    user_inputs = [
        "Hello Alice!",
        "What's the time?",
        "Can you help me?",
        "Thanks!",
        "Goodbye"
    ]
    
    for user_input in user_inputs:
        response = alice.process_input(user_input)
        print(f"You: {user_input}")
        print(f"Alice: {response}\n")

if __name__ == "__main__":
    example_basic_chat()