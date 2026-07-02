"""Entity extraction from text"""

from dataclasses import dataclass
from typing import List, Dict
import re

@dataclass
class Entity:
    """Represents an extracted entity"""
    text: str
    entity_type: str
    start: int
    end: int
    confidence: float = 1.0

class EntityExtractor:
    """Extract named entities and patterns from text"""
    
    def __init__(self):
        """Initialize entity extractor with regex patterns"""
        self.patterns: Dict[str, str] = {
            "email": r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b',
            "phone": r'\b\d{3}[-.]?\d{3}[-.]?\d{4}\b',
            "url": r'https?://[^\s]+',
            "time": r'\b([01]?[0-9]|2[0-3]):[0-5][0-9]\b',
            "date": r'\b\d{1,2}[/-]\d{1,2}[/-]\d{2,4}\b',
            "number": r'\b\d+(?:\.\d+)?\b',
            "currency": r'\$\d+(?:,\d{3})*(?:\.\d{2})?'
        }
    
    def extract(self, text: str) -> List[Entity]:
        """Extract entities from text"""
        entities: List[Entity] = []
        
        for entity_type, pattern in self.patterns.items():
            for match in re.finditer(pattern, text):
                entities.append(Entity(
                    text=match.group(),
                    entity_type=entity_type,
                    start=match.start(),
                    end=match.end()
                ))
        
        entities.sort(key=lambda e: e.start)
        return entities
    
    def extract_by_type(self, text: str, entity_type: str) -> List[str]:
        """Extract entities of a specific type"""
        if entity_type not in self.patterns:
            return []
        
        matches = []
        pattern = self.patterns[entity_type]
        
        for match in re.finditer(pattern, text):
            matches.append(match.group())
        
        return matches
    
    def get_entities_dict(self, text: str) -> Dict[str, List[str]]:
        """Get all entities grouped by type"""
        entities_dict: Dict[str, List[str]] = {}
        entities = self.extract(text)
        
        for entity in entities:
            if entity.entity_type not in entities_dict:
                entities_dict[entity.entity_type] = []
            
            if entity.text not in entities_dict[entity.entity_type]:
                entities_dict[entity.entity_type].append(entity.text)
        
        return entities_dict
    
    def add_pattern(self, entity_type: str, pattern: str):
        """Add custom entity pattern"""
        self.patterns[entity_type] = pattern
    
    def extract_emails(self, text: str) -> List[str]:
        """Extract email addresses"""
        return self.extract_by_type(text, "email")
    
    def extract_phones(self, text: str) -> List[str]:
        """Extract phone numbers"""
        return self.extract_by_type(text, "phone")
    
    def extract_urls(self, text: str) -> List[str]:
        """Extract URLs"""
        return self.extract_by_type(text, "url")
    
    def extract_numbers(self, text: str) -> List[str]:
        """Extract numbers"""
        return self.extract_by_type(text, "number")
    
    def extract_currency(self, text: str) -> List[str]:
        """Extract currency amounts"""
        return self.extract_by_type(text, "currency")