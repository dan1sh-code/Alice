"""Test suite for core modules"""

import pytest
from core.intent_classifier import IntentClassifier
from core.entity_extractor import EntityExtractor
from memory.conversation_store import ConversationStore
from tasks.task_executor import TaskExecutor

class TestIntentClassifier:
    """Test intent classifier"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.classifier = IntentClassifier()
    
    def test_greeting_intent(self):
        """Test greeting intent classification"""
        intent, confidence = self.classifier.classify("Hello Alice")
        assert intent == "greeting"
        assert confidence > 0
    
    def test_farewell_intent(self):
        """Test farewell intent classification"""
        intent, confidence = self.classifier.classify("Goodbye")
        assert intent == "farewell"
        assert confidence > 0

class TestEntityExtractor:
    """Test entity extractor"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.extractor = EntityExtractor()
    
    def test_email_extraction(self):
        """Test email extraction"""
        text = "Contact me at john@example.com"
        emails = self.extractor.extract_emails(text)
        assert "john@example.com" in emails

class TestConversationStore:
    """Test conversation store"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.store = ConversationStore()
    
    def test_add_message(self):
        """Test adding message"""
        self.store.add_message("user", "Hello")
        assert len(self.store.conversations) == 1

class TestTaskExecutor:
    """Test task executor"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.executor = TaskExecutor()
    
    def test_register_task(self):
        """Test task registration"""
        def test_task():
            return "test"
        
        self.executor.register_task("test", test_task)
        assert self.executor.has_task("test")

if __name__ == "__main__":
    pytest.main([__file__, "-v"])