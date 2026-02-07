"""
Voice Shortcuts for WishperFlow
Custom spoken commands that expand to full text blocks
"""

import json
import os
from typing import Optional, Dict


class VoiceShortcuts:
    def __init__(self, shortcuts_file: str = None):
        if shortcuts_file is None:
            shortcuts_file = os.path.join(os.path.dirname(__file__), 'shortcuts.json')
        self.shortcuts_file = shortcuts_file
        self.data = self._load()
    
    def _load(self) -> dict:
        """Load shortcuts from file"""
        default = {
            "shortcuts": {
                # Some default examples
                "my email": "your.email@example.com",
                "today's date": "{DATE}",  # Special placeholder
                "current time": "{TIME}",
            }
        }
        
        if os.path.exists(self.shortcuts_file):
            try:
                with open(self.shortcuts_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except Exception:
                pass
        return default
    
    def _save(self):
        """Save shortcuts to file"""
        try:
            with open(self.shortcuts_file, 'w', encoding='utf-8') as f:
                json.dump(self.data, f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"Error saving shortcuts: {e}")
    
    def _expand_placeholders(self, text: str) -> str:
        """Expand special placeholders like {DATE}, {TIME}"""
        import datetime
        now = datetime.datetime.now()
        
        text = text.replace("{DATE}", now.strftime("%B %d, %Y"))
        text = text.replace("{TIME}", now.strftime("%I:%M %p"))
        text = text.replace("{DATETIME}", now.strftime("%B %d, %Y at %I:%M %p"))
        
        return text
    
    def add_shortcut(self, trigger: str, expansion: str):
        """Add a voice shortcut"""
        self.data["shortcuts"][trigger.lower().strip()] = expansion
        self._save()
    
    def remove_shortcut(self, trigger: str):
        """Remove a shortcut"""
        trigger = trigger.lower().strip()
        if trigger in self.data["shortcuts"]:
            del self.data["shortcuts"][trigger]
            self._save()
    
    def get_shortcuts(self) -> Dict[str, str]:
        """Get all shortcuts"""
        return self.data["shortcuts"]
    
    def check_shortcut(self, text: str) -> Optional[str]:
        """
        Check if text matches a shortcut trigger
        Returns the expansion if matched, None otherwise
        """
        text_lower = text.lower().strip()
        
        # Check for exact match
        if text_lower in self.data["shortcuts"]:
            expansion = self.data["shortcuts"][text_lower]
            return self._expand_placeholders(expansion)
        
        # Check if text starts with a shortcut
        for trigger, expansion in self.data["shortcuts"].items():
            if text_lower == trigger or text_lower.startswith(trigger + " "):
                return self._expand_placeholders(expansion)
        
        return None
    
    def get_shortcut_list(self) -> str:
        """Get formatted list of shortcuts for display"""
        if not self.data["shortcuts"]:
            return "No shortcuts defined."
        
        lines = []
        for trigger, expansion in self.data["shortcuts"].items():
            # Truncate long expansions for display
            display = expansion[:50] + "..." if len(expansion) > 50 else expansion
            display = display.replace("\n", " ")
            lines.append(f'  "{trigger}" → "{display}"')
        
        return "\n".join(lines)


# Test
if __name__ == "__main__":
    print("Testing voice shortcuts...")
    
    shortcuts = VoiceShortcuts()
    
    # Add some test shortcuts
    shortcuts.add_shortcut("my email", "chaitanya@example.com")
    shortcuts.add_shortcut("my address", "123 Main Street\nCity, State 12345")
    shortcuts.add_shortcut("sign off", "Best regards,\nChaitanya")
    shortcuts.add_shortcut("meeting template", """Meeting Notes:
• Date: {DATE}
• Time: {TIME}
• Attendees:
• Agenda:
• Action Items:""")
    
    print("All shortcuts:")
    print(shortcuts.get_shortcut_list())
    
    # Test matching
    test_phrases = [
        "my email",
        "sign off",
        "today's date",
        "meeting template",
        "random text"
    ]
    
    print("\nTesting matches:")
    for phrase in test_phrases:
        result = shortcuts.check_shortcut(phrase)
        print(f'  "{phrase}" → {result if result else "(no match)"}')
