"""Speech to text conversion module"""

from typing import Optional

class SpeechToText:
    """Convert speech to text using Google Speech Recognition"""
    
    def __init__(self):
        """Initialize speech recognition"""
        try:
            import speech_recognition as sr
            self.sr = sr
            self.recognizer = sr.Recognizer()
            self.microphone = sr.Microphone()
        except ImportError:
            print("Warning: speech_recognition not installed")
            self.sr = None
    
    def listen(self, timeout: int = 10, phrase_time_limit: int = None) -> Optional[str]:
        """Listen to microphone and convert speech to text"""
        if not self.sr:
            return "Speech recognition not available"
        
        try:
            with self.microphone as source:
                self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
                print("Listening...")
                
                audio = self.recognizer.listen(
                    source,
                    timeout=timeout,
                    phrase_time_limit=phrase_time_limit
                )
            
            print("Processing audio...")
            text = self.recognizer.recognize_google(audio)
            return text
            
        except self.sr.UnknownValueError:
            return "Could not understand audio"
        except self.sr.RequestError as e:
            return f"Speech recognition service error: {e}"
        except Exception as e:
            return f"Error: {e}"
    
    def listen_from_file(self, audio_file: str) -> Optional[str]:
        """Convert audio file to text"""
        if not self.sr:
            return "Speech recognition not available"
        
        try:
            with self.sr.AudioFile(audio_file) as source:
                audio = self.recognizer.record(source)
            
            text = self.recognizer.recognize_google(audio)
            return text
            
        except Exception as e:
            return f"Error: {e}"