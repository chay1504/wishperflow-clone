"""
Text Cleanup Module for WishperFlow
Uses Groq's LLM to clean up transcribed text with context awareness
"""

from groq import Groq
from config import GROQ_API_KEY, LLM_MODEL, CLEANUP_PROMPT
from context_detector import detect_context, get_context_instructions
from user_dictionary import UserDictionary


class TextCleaner:
    def __init__(self):
        self.client = Groq(api_key=GROQ_API_KEY)
        self.model = LLM_MODEL
        self.dictionary = UserDictionary()
    
    def clean_text(self, text: str, context: str = None) -> str:
        """
        Clean up transcribed text using LLM with context awareness
        
        Args:
            text: Raw transcribed text
            context: Optional context override (email/code/chat/notes/general)
            
        Returns:
            Cleaned and polished text
        """
        if not text or not text.strip():
            return text
        
        # Apply dictionary corrections first
        text = self.dictionary.apply_corrections(text)
        
        # Detect context if not provided
        if context is None:
            context = detect_context()
        
        try:
            # Build the full prompt with context
            context_instructions = get_context_instructions(context)
            dictionary_info = self.dictionary.get_dictionary_prompt()
            
            full_prompt = f"""{CLEANUP_PROMPT.format(text=text)}

{context_instructions}

{dictionary_info}"""
            
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "user",
                        "content": full_prompt
                    }
                ],
                temperature=0.2,  # Lower temperature for consistent output
                max_tokens=2048
            )
            
            cleaned_text = response.choices[0].message.content.strip()
            return cleaned_text
            
        except Exception as e:
            print(f"Text cleanup error: {e}")
            # Return original text if cleanup fails
            return text


# Test the text cleaner
if __name__ == "__main__":
    cleaner = TextCleaner()
    
    # Add test word to dictionary
    cleaner.dictionary.add_word("Chaitanya")
    cleaner.dictionary.add_correction("chai tan ya", "Chaitanya")
    
    test_texts = [
        "hey i am chaitanya and desktop downloads documents music videos",
        "so um i want to like go to the store tomorrow",
        "the meeting is at 3pm and we need to discuss budget which is very important",
        "shopping list milk bread eggs and cheese"
    ]
    
    print("Testing text cleanup with context awareness...")
    print("=" * 60)
    
    for text in test_texts:
        print(f"\n📥 Original: {text}")
        cleaned = cleaner.clean_text(text)
        print(f"📤 Cleaned:  {cleaned}")
        print("-" * 60)
