"""NLP Engine for text processing"""

from transformers import pipeline
from typing import Dict, List, Tuple
import spacy

class NLPEngine:
    """Main NLP processing engine using spaCy and Transformers"""
    
    def __init__(self):
        """Initialize NLP engine with models"""
        try:
            self.nlp = spacy.load("en_core_web_sm")
        except OSError:
            print("Downloading spacy model...")
            import subprocess
            subprocess.run(["python", "-m", "spacy", "download", "en_core_web_sm"])
            self.nlp = spacy.load("en_core_web_sm")
        
        self.sentiment_pipeline = pipeline("sentiment-analysis")
        self.zero_shot_classifier = pipeline("zero-shot-classification")
    
    def process_text(self, text: str) -> Dict:
        """Process text and extract linguistic features"""
        doc = self.nlp(text)
        
        return {
            "tokens": [token.text for token in doc],
            "lemmas": [token.lemma_ for token in doc],
            "pos_tags": [(token.text, token.pos_) for token in doc],
            "entities": [(ent.text, ent.label_) for ent in doc.ents],
            "sentiment": self.get_sentiment(text),
            "text": text
        }
    
    def get_sentiment(self, text: str) -> Dict:
        """Analyze sentiment of text"""
        result = self.sentiment_pipeline(text)[0]
        return {
            "label": result["label"],
            "score": round(result["score"], 4)
        }
    
    def extract_keywords(self, text: str, num_keywords: int = 5) -> List[str]:
        """Extract keywords from text"""
        doc = self.nlp(text)
        keywords = []
        
        for token in doc:
            if token.is_stop or token.is_punct:
                continue
            if token.pos_ in ["NOUN", "VERB", "ADJ"]:
                keywords.append(token.lemma_)
        
        return keywords[:num_keywords]
    
    def classify_text(self, text: str, categories: List[str]) -> Tuple[str, float]:
        """Classify text into categories"""
        result = self.zero_shot_classifier(text, categories)
        top_label = result['labels'][0]
        top_score = result['scores'][0]
        
        return top_label, round(top_score, 4)
    
    def summarize_entities(self, text: str) -> Dict[str, List[str]]:
        """Get named entities grouped by type"""
        doc = self.nlp(text)
        entities = {}
        
        for ent in doc.ents:
            if ent.label_ not in entities:
                entities[ent.label_] = []
            entities[ent.label_].append(ent.text)
        
        return entities