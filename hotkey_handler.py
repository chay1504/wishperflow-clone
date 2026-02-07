"""
Hotkey Handler Module for WishperFlow
Handles global hotkey registration and detection
Supports both toggle and hold-to-record modes
"""

import keyboard
import threading
from typing import Callable, Optional


class HotkeyHandler:
    def __init__(self, hotkey: str = "ctrl+win"):
        self.hotkey = hotkey
        self.on_press_callback: Optional[Callable] = None
        self.on_release_callback: Optional[Callable] = None
        self._registered = False
        self._press_hook = None
        self._release_hook = None
        self._is_pressed = False
    
    def register_hold(self, on_press: Callable, on_release: Callable) -> bool:
        """
        Register hotkey for hold-to-record mode
        
        Args:
            on_press: Function to call when hotkey is pressed (start recording)
            on_release: Function to call when hotkey is released (stop recording)
            
        Returns:
            True if registration successful
        """
        if self._registered:
            self.unregister()
        
        try:
            self.on_press_callback = on_press
            self.on_release_callback = on_release
            
            # Register for key press
            self._press_hook = keyboard.on_press_key(
                self.hotkey.split('+')[-1],  # Get the last key (e.g., 'win' from 'ctrl+win')
                self._on_key_event,
                suppress=False
            )
            
            # Register for key release
            self._release_hook = keyboard.on_release_key(
                self.hotkey.split('+')[-1],
                self._on_key_release,
                suppress=False
            )
            
            self._registered = True
            print(f"✅ Hotkey '{self.hotkey}' registered (hold mode)")
            return True
            
        except Exception as e:
            print(f"❌ Hotkey registration error: {e}")
            return False
    
    def _check_modifiers(self) -> bool:
        """Check if required modifier keys are pressed"""
        parts = self.hotkey.lower().split('+')
        for part in parts[:-1]:  # All except last key
            if part == 'ctrl' and not keyboard.is_pressed('ctrl'):
                return False
            if part == 'alt' and not keyboard.is_pressed('alt'):
                return False
            if part == 'shift' and not keyboard.is_pressed('shift'):
                return False
        return True
    
    def _on_key_event(self, event):
        """Handle key press event"""
        if self._is_pressed:
            return  # Already pressed, ignore repeats
        
        if self._check_modifiers():
            self._is_pressed = True
            if self.on_press_callback:
                threading.Thread(target=self.on_press_callback, daemon=True).start()
    
    def _on_key_release(self, event):
        """Handle key release event"""
        if self._is_pressed:
            self._is_pressed = False
            if self.on_release_callback:
                threading.Thread(target=self.on_release_callback, daemon=True).start()
    
    def register_toggle(self, callback: Callable) -> bool:
        """
        Register hotkey for toggle mode
        
        Args:
            callback: Function to call when hotkey is pressed
            
        Returns:
            True if registration successful
        """
        if self._registered:
            self.unregister()
        
        try:
            self.on_press_callback = callback
            self._press_hook = keyboard.add_hotkey(
                self.hotkey,
                self._on_toggle_press,
                suppress=True
            )
            self._registered = True
            print(f"✅ Hotkey '{self.hotkey}' registered (toggle mode)")
            return True
            
        except Exception as e:
            print(f"❌ Hotkey registration error: {e}")
            return False
    
    def _on_toggle_press(self):
        """Handle toggle mode press"""
        if self.on_press_callback:
            threading.Thread(target=self.on_press_callback, daemon=True).start()
    
    def unregister(self):
        """Unregister the hotkey"""
        if self._registered:
            try:
                if self._press_hook:
                    keyboard.unhook(self._press_hook)
                if self._release_hook:
                    keyboard.unhook(self._release_hook)
                self._registered = False
                self._press_hook = None
                self._release_hook = None
                self._is_pressed = False
                print(f"✅ Hotkey '{self.hotkey}' unregistered")
            except Exception as e:
                print(f"❌ Hotkey unregistration error: {e}")
    
    def is_registered(self) -> bool:
        """Check if hotkey is currently registered"""
        return self._registered


# Test the hotkey handler
if __name__ == "__main__":
    print("Testing hotkey handler in HOLD mode...")
    print("Hold Ctrl+Win to test")
    print("Press Escape to exit")
    
    handler = HotkeyHandler("ctrl+win")
    
    def on_press():
        print("🟢 PRESSED - Recording started!")
    
    def on_release():
        print("🔴 RELEASED - Recording stopped!")
    
    handler.register_hold(on_press, on_release)
    
    keyboard.wait('escape')
    handler.unregister()
    print("Test complete!")
