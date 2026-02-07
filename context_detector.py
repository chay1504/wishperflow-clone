"""
Context Detector for WishperFlow
Detects the active application to determine formatting context
"""

import ctypes
from ctypes import wintypes
import re


# Windows API
user32 = ctypes.windll.user32


def get_active_window_title() -> str:
    """Get the title of the currently active window"""
    try:
        hwnd = user32.GetForegroundWindow()
        length = user32.GetWindowTextLengthW(hwnd) + 1
        buffer = ctypes.create_unicode_buffer(length)
        user32.GetWindowTextW(hwnd, buffer, length)
        return buffer.value
    except Exception:
        return ""


def detect_context() -> str:
    """
    Detect the context based on active window
    
    Returns one of:
    - "email" - Email clients (Outlook, Gmail)
    - "code" - Code editors (VS Code, PyCharm, terminal)
    - "chat" - Messaging apps (WhatsApp, Slack, Discord, Telegram)
    - "notes" - Note-taking (Notion, Notepad, Word)
    - "general" - Default/unknown
    """
    title = get_active_window_title().lower()
    
    # Email contexts
    email_patterns = [
        'outlook', 'gmail', 'mail', 'inbox', 'compose', 
        'yahoo mail', 'protonmail', 'thunderbird'
    ]
    if any(p in title for p in email_patterns):
        return "email"
    
    # Code contexts
    code_patterns = [
        'visual studio', 'vs code', 'vscode', 'pycharm', 'intellij',
        'sublime', 'atom', 'notepad++', 'terminal', 'powershell',
        'cmd', 'command prompt', 'git bash', 'wsl', '.py', '.js', '.ts',
        '.html', '.css', '.java', '.cpp', 'jupyter'
    ]
    if any(p in title for p in code_patterns):
        return "code"
    
    # Chat contexts
    chat_patterns = [
        'whatsapp', 'telegram', 'discord', 'slack', 'teams',
        'messenger', 'signal', 'skype', 'zoom chat', 'messages'
    ]
    if any(p in title for p in chat_patterns):
        return "chat"
    
    # Notes contexts
    notes_patterns = [
        'notion', 'notepad', 'word', 'docs', 'google docs',
        'onenote', 'evernote', 'obsidian', 'typora', 'notion'
    ]
    if any(p in title for p in notes_patterns):
        return "notes"
    
    return "general"


def get_context_instructions(context: str) -> str:
    """Get formatting instructions based on detected context with rich formatting support"""
    
    instructions = {
        "email": """
Context: EMAIL - User is writing an email.
FORMATTING RULES:
- Use **bold** for key dates, deadlines, and important terms
- Use *italic* for names or referenced items
- Use bullet points for action items or lists
- Keep professional structure but apply rich formatting
- Headers only if email has multiple distinct sections
- Format greetings and sign-offs properly

Example email structure:
Subject line in **bold** if mentioned
Greeting
Body with **important dates** and *names* highlighted
- Action items as bullets
Sign-off
""",
        "code": """
Context: CODE - User is in a code editor.
FORMATTING RULES:
- MINIMAL formatting - preserve raw text mostly
- DO NOT change technical terms, variable names, or code syntax
- Keep camelCase, snake_case, PascalCase intact
- If it sounds like a comment, format as: // comment text
- Use ` backticks ` for inline code references
- No headings or bullets unless explicitly listing steps
- Technical accuracy over aesthetics
""",
        "chat": """
Context: CHAT - User is messaging someone.
FORMATTING RULES:
- Keep it casual and conversational
- MINIMAL formatting - this is a chat, not a document
- Simple bullets only if absolutely needed for clarity
- No headings or subheadings
- **Bold** only for very important words
- Short, direct sentences
- Preserve informal tone and emojis if used
""",
        "notes": """
Context: NOTES - User is taking notes.
FORMATTING RULES:
- FULL RICH FORMATTING enabled
- Use # for main topics/headings
- Use ## for subtopics/subheadings
- **Bold** for key terms, definitions, important points
- *Italic* for examples, quotes, secondary info
- Multi-level bullet points for hierarchical info:
  • Main point
    - Sub-point
      · Detail
- Organize content for scannability
- Group related items under headings
- Make it easy to review later
""",
        "general": """
Context: GENERAL
FORMATTING RULES:
- Analyze content to determine appropriate formatting
- Simple text → minimal formatting
- Structured content → use headings and bullets
- Lists → bullet points with nesting if needed
- Emphasis words → **bold** or *italic*
- Adapt formatting to content complexity
- Default to clean, readable output
"""
    }
    
    return instructions.get(context, instructions["general"])


# Test
if __name__ == "__main__":
    print("Testing context detector...")
    print(f"Active window: {get_active_window_title()}")
    print(f"Detected context: {detect_context()}")
    print(f"Instructions: {get_context_instructions(detect_context())}")
