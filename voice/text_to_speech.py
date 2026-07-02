"""Text to speech conversion module"""

import os
from typing import Optional

class TextToSpeech:
    """Convert text to speech"""
    
    def __init__(self, language: str = 'en'):
        """Initialize text to speech"""
        self.language = language
        try:
            from gtts import gTTS
            self.gTTS = gTTS
        except ImportError:
            print("Warning: gtts not installed")
            self.gTTS = None
    
    def speak(self, text: str, output_file: str = "output.mp3", auto_play: bool = False) -> bool:
        """Convert text to speech and optionally play"""
        if not self.gTTS:
            print("Text-to-speech not available")
            return False
        
        try:
            tts = self.gTTS(text=text, lang=self.language, slow=False)
            tts.save(output_file)
            
            if auto_play:
                self._play_audio(output_file)
            
            return True
            
        except Exception as e:
            print(f"Error: {e}")
            return False
    
    def _play_audio(self, file_path: str):
        """Play audio file"""
        try:
            system = os.uname().sysname if hasattr(os, 'uname') else 'Windows'
            
            if system == 'Darwin':
                os.system(f"afplay {file_path}")
            elif system == 'Linux':
                os.system(f"aplay {file_path}")
            elif system == 'Windows':
                os.system(f"start {file_path}")
                
        except Exception as e:
            print(f"Could not play audio: {e}")
    
    def set_language(self, language: str):
        """Set language for speech"""
        self.language = language
    
    def get_supported_languages(self) -> list:
        """Get list of supported languages"""
        return [
            'en', 'es', 'fr', 'de', 'it', 'pt', 'ru', 'ja',
            'ko', 'zh-CN', 'zh-TW', 'hi', 'ar', 'id'
        ]