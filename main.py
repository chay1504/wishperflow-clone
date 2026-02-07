"""
WishperFlow - Voice to Text with LLM Cleanup
Main application with system tray and advanced features
"""

import threading
import time
import sys
import os
from PIL import Image, ImageDraw
import pystray
from pystray import MenuItem as Item

from config import HOTKEY, RECORDING_MODE
from audio_recorder import AudioRecorder
from transcriber import Transcriber
from text_cleaner import TextCleaner
from hotkey_handler import HotkeyHandler
from auto_paste import auto_paste
from context_detector import detect_context
from voice_shortcuts import VoiceShortcuts
from user_dictionary import UserDictionary


class WishperFlow:
    def __init__(self):
        self.recorder = AudioRecorder()
        self.transcriber = Transcriber()
        self.cleaner = TextCleaner()
        self.hotkey_handler = HotkeyHandler(HOTKEY)
        self.shortcuts = VoiceShortcuts()
        self.dictionary = UserDictionary()
        
        self.is_processing = False
        self.tray_icon = None
        self._create_tray_icon()
        
        # For logging without terminal
        self.log_file = os.path.join(os.path.dirname(__file__), 'wishperflow.log')
    
    def log(self, message: str):
        """Log message to file"""
        timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
        log_entry = f"[{timestamp}] {message}\n"
        try:
            with open(self.log_file, 'a', encoding='utf-8') as f:
                f.write(log_entry)
        except:
            pass
    
    def _create_icon_image(self, color: str = "green", offset: int = 0) -> Image.Image:
        """Create icon for system tray with optional offset for vibration"""
        size = 64
        image = Image.new('RGBA', (size, size), (0, 0, 0, 0))
        draw = ImageDraw.Draw(image)
        
        colors = {
            "green": (76, 175, 80, 255),
            "red": (244, 67, 54, 255),
            "blue": (33, 150, 243, 255),
            "gray": (158, 158, 158, 255),
        }
        
        fill_color = colors.get(color, colors["green"])
        
        margin = 4
        draw.ellipse(
            [margin + offset, margin, size - margin + offset, size - margin],
            fill=fill_color,
            outline=(255, 255, 255, 255),
            width=2
        )
        
        mic_color = (255, 255, 255, 255)
        center_x, center_y = size // 2, size // 2
        
        draw.rounded_rectangle(
            [center_x - 6, center_y - 14, center_x + 6, center_y + 4],
            radius=4,
            fill=mic_color
        )
        
        draw.arc(
            [center_x - 10, center_y - 4, center_x + 10, center_y + 12],
            start=0, end=180,
            fill=mic_color,
            width=2
        )
        draw.line(
            [center_x, center_y + 12, center_x, center_y + 18],
            fill=mic_color,
            width=2
        )
        draw.line(
            [center_x - 6, center_y + 18, center_x + 6, center_y + 18],
            fill=mic_color,
            width=2
        )
        
        return image
    
    def _update_icon(self, color: str, offset: int = 0):
        """Update the tray icon color"""
        if self.tray_icon:
            self.tray_icon.icon = self._create_icon_image(color, offset)
    
    def _open_settings(self, icon=None, item=None):
        """Open settings GUI"""
        def run_settings():
            from settings_gui import SettingsGUI
            gui = SettingsGUI()
            gui.show()
        threading.Thread(target=run_settings, daemon=True).start()
    
    def _create_tray_icon(self):
        """Create the system tray icon"""
        mode_text = "Hold Ctrl+Win" if RECORDING_MODE == "hold" else f"Press {HOTKEY}"
        
        menu = pystray.Menu(
            Item("WishperFlow", lambda: None, enabled=False),
            Item("─────────────", lambda: None, enabled=False),
            Item(mode_text, lambda: None, enabled=False),
            Item("─────────────", lambda: None, enabled=False),
            Item("⚙️ Settings", self._open_settings),
            Item("Exit", self._on_exit)
        )
        
        self.tray_icon = pystray.Icon(
            "WishperFlow",
            self._create_icon_image("green"),
            f"WishperFlow - {mode_text}",
            menu
        )
    
    def _animate_recording(self):
        """Animate the tray icon while recording"""
        offset = 0
        direction = 1
        
        while self.recorder.is_recording():
            # Vibration effect: shift left and right
            if offset > 2: direction = -1
            if offset < -2: direction = 1
            offset += direction * 2
            
            self._update_icon("red", offset)
            time.sleep(0.05)  # Fast vibration

    def _on_hotkey_press(self):
        """Handle hotkey press - start recording"""
        if self.is_processing:
            self.log("Still processing...")
            return
        self._start_recording()
    
    def _on_hotkey_release(self):
        """Handle hotkey release - stop and process"""
        if self.recorder.is_recording():
            self._stop_and_process()
    
    def _on_hotkey_toggle(self):
        """Handle toggle mode"""
        if self.is_processing:
            return
        if self.recorder.is_recording():
            self._stop_and_process()
        else:
            self._start_recording()
    
    def _start_recording(self):
        """Start audio recording"""
        self.log("Recording started")
        # Start recording first
        self.recorder.start_recording()
        # Then start animation in background
        threading.Thread(target=self._animate_recording, daemon=True).start()
    
    def _stop_and_process(self):
        """Stop recording and process"""
        self.log("Processing...")
        self._update_icon("blue")
        self.is_processing = True
        
        try:
            audio_file = self.recorder.stop_recording()
            
            if not audio_file:
                self.log("No audio recorded")
                self._finish_processing()
                return
            
            # Transcribe
            self.log("Transcribing...")
            transcription = self.transcriber.transcribe(audio_file)
            
            if not transcription:
                self.log("Transcription failed")
                self._finish_processing()
                return
            
            self.log(f"Raw: {transcription}")
            
            # Check for voice shortcuts FIRST
            shortcut_result = self.shortcuts.check_shortcut(transcription)
            if shortcut_result:
                self.log(f"Shortcut matched: {shortcut_result}")
                time.sleep(0.2)
                auto_paste(shortcut_result)
                self.log("Shortcut pasted!")
                self.recorder.cleanup()
                self._finish_processing()
                return
            
            # Detect context
            context = detect_context()
            self.log(f"Context: {context}")
            
            # Clean with LLM (includes context + dictionary)
            self.log("Cleaning...")
            cleaned_text = self.cleaner.clean_text(transcription, context)
            
            if cleaned_text:
                self.log(f"Cleaned: {cleaned_text}")
                time.sleep(0.2)
                auto_paste(cleaned_text)
                self.log("Pasted!")
            
            self.recorder.cleanup()
            
        except Exception as e:
            self.log(f"Error: {e}")
        
        finally:
            self._finish_processing()
    
    def _finish_processing(self):
        """Reset state after processing"""
        self._update_icon("green")
        self.is_processing = False
        self.log("Ready")
    
    def _on_exit(self, icon=None, item=None):
        """Exit application"""
        self.log("Exiting...")
        self.hotkey_handler.unregister()
        if self.tray_icon:
            self.tray_icon.stop()
        sys.exit(0)
    
    def run(self):
        """Run the application"""
        self.log("WishperFlow Started!")
        self.log(f"Hotkey: {HOTKEY}, Mode: {RECORDING_MODE}")
        
        if RECORDING_MODE == "hold":
            if not self.hotkey_handler.register_hold(
                self._on_hotkey_press,
                self._on_hotkey_release
            ):
                self.log("Failed to register hotkey")
                return
        else:
            if not self.hotkey_handler.register_toggle(self._on_hotkey_toggle):
                self.log("Failed to register hotkey")
                return
        
        self.log("Ready!")
        
        try:
            self.tray_icon.run()
        except KeyboardInterrupt:
            self._on_exit()


def main():
    app = WishperFlow()
    app.run()


if __name__ == "__main__":
    main()
