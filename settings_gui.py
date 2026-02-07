"""
Settings GUI for WishperFlow
Manage dictionary, shortcuts, and settings
"""

import tkinter as tk
from tkinter import ttk, messagebox
import os
import sys

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from user_dictionary import UserDictionary
from voice_shortcuts import VoiceShortcuts


class SettingsGUI:
    def __init__(self):
        self.dictionary = UserDictionary()
        self.shortcuts = VoiceShortcuts()
        self.window = None
    
    def show(self):
        """Show the settings window"""
        if self.window and self.window.winfo_exists():
            self.window.lift()
            return
        
        self.window = tk.Tk()
        self.window.title("WishperFlow Settings")
        self.window.geometry("500x450")
        self.window.configure(bg="#1e1e1e")
        
        # Create notebook (tabs)
        style = ttk.Style()
        style.theme_use('clam')
        style.configure('TNotebook', background='#1e1e1e')
        style.configure('TNotebook.Tab', background='#2d2d2d', foreground='white', padding=[10, 5])
        style.map('TNotebook.Tab', background=[('selected', '#4CAF50')])
        
        notebook = ttk.Notebook(self.window)
        notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Dictionary Tab
        dict_frame = tk.Frame(notebook, bg="#2d2d2d")
        notebook.add(dict_frame, text="📚 Dictionary")
        self._create_dictionary_tab(dict_frame)
        
        # Shortcuts Tab
        shortcuts_frame = tk.Frame(notebook, bg="#2d2d2d")
        notebook.add(shortcuts_frame, text="⚡ Shortcuts")
        self._create_shortcuts_tab(shortcuts_frame)
        
        # About Tab
        about_frame = tk.Frame(notebook, bg="#2d2d2d")
        notebook.add(about_frame, text="ℹ️ About")
        self._create_about_tab(about_frame)
        
        self.window.mainloop()
    
    def _create_dictionary_tab(self, parent):
        """Create the dictionary management tab"""
        # Title
        tk.Label(parent, text="Custom Words & Corrections", 
                 bg="#2d2d2d", fg="white", font=("Arial", 12, "bold")).pack(pady=10)
        
        # Add word section
        add_frame = tk.Frame(parent, bg="#2d2d2d")
        add_frame.pack(fill='x', padx=20, pady=5)
        
        tk.Label(add_frame, text="Add word:", bg="#2d2d2d", fg="white").pack(side='left')
        self.word_entry = tk.Entry(add_frame, width=25)
        self.word_entry.pack(side='left', padx=5)
        tk.Button(add_frame, text="Add", command=self._add_word, 
                  bg="#4CAF50", fg="white").pack(side='left')
        
        # Words list
        tk.Label(parent, text="Your words:", bg="#2d2d2d", fg="gray").pack(anchor='w', padx=20)
        
        self.words_listbox = tk.Listbox(parent, height=6, bg="#1e1e1e", fg="white",
                                         selectbackground="#4CAF50")
        self.words_listbox.pack(fill='x', padx=20, pady=5)
        self._refresh_words_list()
        
        tk.Button(parent, text="Remove Selected", command=self._remove_word,
                  bg="#f44336", fg="white").pack(pady=5)
        
        # Correction section
        tk.Label(parent, text="Add correction (misheard → correct):", 
                 bg="#2d2d2d", fg="white").pack(anchor='w', padx=20, pady=(10, 0))
        
        corr_frame = tk.Frame(parent, bg="#2d2d2d")
        corr_frame.pack(fill='x', padx=20, pady=5)
        
        self.misheard_entry = tk.Entry(corr_frame, width=15)
        self.misheard_entry.pack(side='left')
        tk.Label(corr_frame, text="→", bg="#2d2d2d", fg="white").pack(side='left', padx=5)
        self.correct_entry = tk.Entry(corr_frame, width=15)
        self.correct_entry.pack(side='left')
        tk.Button(corr_frame, text="Add", command=self._add_correction,
                  bg="#4CAF50", fg="white").pack(side='left', padx=5)
    
    def _create_shortcuts_tab(self, parent):
        """Create the voice shortcuts tab"""
        tk.Label(parent, text="Voice Shortcuts", 
                 bg="#2d2d2d", fg="white", font=("Arial", 12, "bold")).pack(pady=10)
        
        tk.Label(parent, text="Say a trigger phrase → Get expanded text", 
                 bg="#2d2d2d", fg="gray").pack()
        
        # Add shortcut section
        tk.Label(parent, text="Trigger phrase:", bg="#2d2d2d", fg="white").pack(anchor='w', padx=20, pady=(10, 0))
        self.trigger_entry = tk.Entry(parent, width=40)
        self.trigger_entry.pack(padx=20, pady=2)
        
        tk.Label(parent, text="Expands to:", bg="#2d2d2d", fg="white").pack(anchor='w', padx=20)
        self.expansion_text = tk.Text(parent, height=4, width=40, bg="#1e1e1e", fg="white")
        self.expansion_text.pack(padx=20, pady=2)
        
        tk.Button(parent, text="Add Shortcut", command=self._add_shortcut,
                  bg="#4CAF50", fg="white").pack(pady=5)
        
        # Shortcuts list
        tk.Label(parent, text="Your shortcuts:", bg="#2d2d2d", fg="gray").pack(anchor='w', padx=20, pady=(10, 0))
        
        self.shortcuts_listbox = tk.Listbox(parent, height=5, bg="#1e1e1e", fg="white",
                                             selectbackground="#4CAF50")
        self.shortcuts_listbox.pack(fill='x', padx=20, pady=5)
        self._refresh_shortcuts_list()
        
        tk.Button(parent, text="Remove Selected", command=self._remove_shortcut,
                  bg="#f44336", fg="white").pack(pady=5)
    
    def _create_about_tab(self, parent):
        """Create the about tab"""
        tk.Label(parent, text="WishperFlow", bg="#2d2d2d", fg="white",
                 font=("Arial", 16, "bold")).pack(pady=20)
        
        tk.Label(parent, text="Voice to Text with AI Cleanup", 
                 bg="#2d2d2d", fg="gray").pack()
        
        tk.Label(parent, text="\nHotkey: Ctrl+Win (hold while speaking)", 
                 bg="#2d2d2d", fg="white").pack()
        
        tk.Label(parent, text="\nFeatures:", bg="#2d2d2d", fg="white").pack()
        features = [
            "• AI-powered transcription cleanup",
            "• Context-aware formatting",
            "• Personal dictionary",
            "• Voice shortcuts"
        ]
        for f in features:
            tk.Label(parent, text=f, bg="#2d2d2d", fg="#4CAF50").pack()
    
    def _refresh_words_list(self):
        """Refresh the words listbox"""
        self.words_listbox.delete(0, tk.END)
        for word in self.dictionary.get_words():
            self.words_listbox.insert(tk.END, word)
        for misheard, correct in self.dictionary.get_corrections().items():
            self.words_listbox.insert(tk.END, f"{misheard} → {correct}")
    
    def _refresh_shortcuts_list(self):
        """Refresh the shortcuts listbox"""
        self.shortcuts_listbox.delete(0, tk.END)
        for trigger, expansion in self.shortcuts.get_shortcuts().items():
            display = expansion[:30].replace("\n", " ") + ("..." if len(expansion) > 30 else "")
            self.shortcuts_listbox.insert(tk.END, f"{trigger} → {display}")
    
    def _add_word(self):
        word = self.word_entry.get().strip()
        if word:
            self.dictionary.add_word(word)
            self.word_entry.delete(0, tk.END)
            self._refresh_words_list()
    
    def _remove_word(self):
        selection = self.words_listbox.curselection()
        if selection:
            item = self.words_listbox.get(selection[0])
            if "→" in item:
                misheard = item.split("→")[0].strip()
                self.dictionary.remove_correction(misheard)
            else:
                self.dictionary.remove_word(item)
            self._refresh_words_list()
    
    def _add_correction(self):
        misheard = self.misheard_entry.get().strip()
        correct = self.correct_entry.get().strip()
        if misheard and correct:
            self.dictionary.add_correction(misheard, correct)
            self.misheard_entry.delete(0, tk.END)
            self.correct_entry.delete(0, tk.END)
            self._refresh_words_list()
    
    def _add_shortcut(self):
        trigger = self.trigger_entry.get().strip()
        expansion = self.expansion_text.get("1.0", tk.END).strip()
        if trigger and expansion:
            self.shortcuts.add_shortcut(trigger, expansion)
            self.trigger_entry.delete(0, tk.END)
            self.expansion_text.delete("1.0", tk.END)
            self._refresh_shortcuts_list()
    
    def _remove_shortcut(self):
        selection = self.shortcuts_listbox.curselection()
        if selection:
            item = self.shortcuts_listbox.get(selection[0])
            trigger = item.split("→")[0].strip()
            self.shortcuts.remove_shortcut(trigger)
            self._refresh_shortcuts_list()


# Run standalone
if __name__ == "__main__":
    gui = SettingsGUI()
    gui.show()
