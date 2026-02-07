"""
Auto Paste Module for WishperFlow
Copies text to clipboard and simulates Ctrl+V to paste
"""

import pyperclip
import keyboard
import time


def auto_paste(text: str) -> bool:
    """
    Copy text to clipboard and simulate paste action
    
    Args:
        text: Text to paste
        
    Returns:
        True if successful, False otherwise
    """
    if not text:
        return False
    
    try:
        # Copy text to clipboard
        pyperclip.copy(text)
        
        # Small delay to ensure clipboard is ready
        time.sleep(0.1)
        
        # Simulate Ctrl+V to paste
        keyboard.send('ctrl+v')
        
        print(f"📋 Pasted: {text[:50]}..." if len(text) > 50 else f"📋 Pasted: {text}")
        return True
        
    except Exception as e:
        print(f"❌ Paste error: {e}")
        return False


# Test the auto paste
if __name__ == "__main__":
    print("Testing auto paste...")
    print("Open a text editor and click into it within 3 seconds...")
    time.sleep(3)
    
    test_text = "Hello! This is a test from WishperFlow."
    success = auto_paste(test_text)
    
    if success:
        print("✅ Auto paste successful!")
    else:
        print("❌ Auto paste failed")
