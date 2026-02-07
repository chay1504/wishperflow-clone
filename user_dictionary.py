"""
User Dictionary for WishperFlow
Learns and stores user's custom words, names, and corrections
"""

import json
import os
from typing import List, Dict


class UserDictionary:
    def __init__(self, dictionary_file: str = None):
        if dictionary_file is None:
            dictionary_file = os.path.join(os.path.dirname(__file__), 'dictionary.json')
        self.dictionary_file = dictionary_file
        self.data = self._load()
    
    def _load(self) -> dict:
        """Load dictionary from file"""
        default = {
            "words": [],  # Custom words (names, technical terms)
            "corrections": {},  # Misheard → correct spelling
            "acronyms": {}  # Acronym → full form (for context)
        }
        
        if os.path.exists(self.dictionary_file):
            try:
                with open(self.dictionary_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    # Merge with defaults to ensure all keys exist
                    for key in default:
                        if key not in data:
                            data[key] = default[key]
                    return data
            except Exception:
                pass
        return default
    
    def _save(self):
        """Save dictionary to file"""
        try:
            with open(self.dictionary_file, 'w', encoding='utf-8') as f:
                json.dump(self.data, f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"Error saving dictionary: {e}")
    
    # ===== Words =====
    def add_word(self, word: str):
        """Add a custom word to the dictionary"""
        word = word.strip()
        if word and word not in self.data["words"]:
            self.data["words"].append(word)
            self._save()
    
    def remove_word(self, word: str):
        """Remove a word from the dictionary"""
        if word in self.data["words"]:
            self.data["words"].remove(word)
            self._save()
    
    def get_words(self) -> List[str]:
        """Get all custom words"""
        return self.data["words"]
    
    # ===== Corrections =====
    def add_correction(self, misheard: str, correct: str):
        """Add a correction mapping (e.g., 'chai tan ya' → 'Chaitanya')"""
        self.data["corrections"][misheard.lower()] = correct
        self._save()
    
    def remove_correction(self, misheard: str):
        """Remove a correction"""
        if misheard.lower() in self.data["corrections"]:
            del self.data["corrections"][misheard.lower()]
            self._save()
    
    def get_corrections(self) -> Dict[str, str]:
        """Get all corrections"""
        return self.data["corrections"]
    
    def apply_corrections(self, text: str) -> str:
        """Apply all corrections to text"""
        result = text
        for misheard, correct in self.data["corrections"].items():
            # Case-insensitive replacement
            import re
            pattern = re.compile(re.escape(misheard), re.IGNORECASE)
            result = pattern.sub(correct, result)
        return result
    
    # ===== Acronyms =====
    def add_acronym(self, acronym: str, full_form: str):
        """Add an acronym definition"""
        self.data["acronyms"][acronym.upper()] = full_form
        self._save()
    
    def remove_acronym(self, acronym: str):
        """Remove an acronym"""
        if acronym.upper() in self.data["acronyms"]:
            del self.data["acronyms"][acronym.upper()]
            self._save()
    
    def get_acronyms(self) -> Dict[str, str]:
        """Get all acronyms"""
        return self.data["acronyms"]
    
    def get_dictionary_prompt(self) -> str:
        """Get dictionary info formatted for LLM prompt"""
        if not self.data["words"] and not self.data["corrections"]:
            return ""
        
        lines = ["USER'S CUSTOM DICTIONARY:"]
        
        if self.data["words"]:
            lines.append(f"Known words/names (spell correctly): {', '.join(self.data['words'])}")
        
        if self.data["corrections"]:
            corrections = [f'"{k}" should be "{v}"' for k, v in self.data["corrections"].items()]
            lines.append(f"Corrections: {'; '.join(corrections)}")
        
        return "\n".join(lines)


# Test
if __name__ == "__main__":
    print("Testing user dictionary...")
    
    dict_obj = UserDictionary()
    
    # Add some test data
    dict_obj.add_word("Chaitanya")
    dict_obj.add_word("WishperFlow")
    dict_obj.add_correction("chai tan ya", "Chaitanya")
    dict_obj.add_correction("wisper flow", "WishperFlow")
    dict_obj.add_acronym("LLM", "Large Language Model")
    
    print(f"Words: {dict_obj.get_words()}")
    print(f"Corrections: {dict_obj.get_corrections()}")
    print(f"Acronyms: {dict_obj.get_acronyms()}")
    print(f"\nPrompt:\n{dict_obj.get_dictionary_prompt()}")
    
    # Test correction
    test_text = "Hey I am chai tan ya and I use wisper flow"
    print(f"\nOriginal: {test_text}")
    print(f"Corrected: {dict_obj.apply_corrections(test_text)}")
