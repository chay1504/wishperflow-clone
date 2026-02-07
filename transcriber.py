"""
Transcription Module for WishperFlow
Uses Groq's Whisper API for speech-to-text
"""

from groq import Groq
from config import GROQ_API_KEY, WHISPER_MODEL


class Transcriber:
    def __init__(self):
        self.client = Groq(api_key=GROQ_API_KEY)
        self.model = WHISPER_MODEL
    
    def transcribe(self, audio_file_path: str) -> str:
        """
        Transcribe audio file to text using Groq Whisper API
        
        Args:
            audio_file_path: Path to the audio file (WAV format)
            
        Returns:
            Transcribed text
        """
        try:
            with open(audio_file_path, "rb") as audio_file:
                transcription = self.client.audio.transcriptions.create(
                    file=audio_file,
                    model=self.model,
                    response_format="text",
                    language="en"  # Can be changed or auto-detected
                )
            
            print(f"📝 Transcription: {transcription}")
            return transcription
            
        except Exception as e:
            print(f"❌ Transcription error: {e}")
            return None


# Test the transcriber
if __name__ == "__main__":
    import sys
    
    transcriber = Transcriber()
    
    # Test with a sample audio file if provided
    if len(sys.argv) > 1:
        audio_file = sys.argv[1]
        result = transcriber.transcribe(audio_file)
        if result:
            print(f"✅ Transcription successful: {result}")
        else:
            print("❌ Transcription failed")
    else:
        print("Usage: python transcriber.py <audio_file.wav>")
        print("Testing API connection...")
        try:
            models = transcriber.client.models.list()
            print("✅ Groq API connection successful!")
        except Exception as e:
            print(f"❌ Groq API connection failed: {e}")
