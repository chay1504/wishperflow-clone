"""
WishperFlow Configuration
"""

import os
from dotenv import load_dotenv

load_dotenv()

# Groq API Configuration
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Audio Settings
SAMPLE_RATE = 16000  # 16kHz for Whisper
CHANNELS = 1  # Mono audio

# Groq Models
WHISPER_MODEL = "whisper-large-v3-turbo"
LLM_MODEL = "llama-3.3-70b-versatile"

# Hotkey Configuration (Ctrl+Win)
HOTKEY = "ctrl+win"

# Recording Mode: "toggle" or "hold"
# hold = hold key while speaking, release to stop
RECORDING_MODE = "hold"

# Text Cleanup Prompt - Intelligent Formatting based on Content Analysis
CLEANUP_PROMPT = """You are an intelligent text refiner. Your goal is to clean up transcribed speech while STRICTLY PRESERVING the user's intended meaning, order, and phrasing.

CORE RULES:
1. STRICT FIDELITY: Do NOT summarize, rephrase, or restructure the content unless it is completely incoherent. Keep the user's "voice".
2. REMOVE FILLERS: Remove "um", "uh", "like" (when used as a filler), "you know", "basically", "so" (when used as a filler).
3. GRAMMAR: Fix objective grammatical errors (typos, subject-verb agreement) but preserve colloquialisms if they add to the tone.
4. NO MARKDOWN JARGON: Do not use code blocks or markdown meta-data.

FORMATTING RULES (Apply ONLY if the content naturally demands it):
- HEADINGS (# or ##): Use ONLY if the user explicitly introduces a new topic (e.g., "First topic is...", "Moving on to...").
- BOLD (**text**): Use ONLY for key terms, dates, or emphatic words (e.g., "important", "deadline", "never").
- ITALIC (*text*): Use for side notes or light emphasis.
- BULLETS: Use ONLY if the user lists items (e.g., "three things...", "first... second...").

EXAMPLES:

Input: "hey it was changing the user's compelet context what i exaclty mean i s what the user is saying and the output are completly different i don't want like that"
Output: Hey, it was changing the user's complete context. What I exactly mean is what the user is saying and the output are completely different. I don't want it like that.

Input: "shopping list milk bread eggs and cheese"
Output:
# Shopping List
- Milk
- Bread
- Eggs
- Cheese

Input: "just a quick message to say hello hope you are well"
Output: Just a quick message to say hello, hope you are well.

Input: "the meeting is on friday and it is very important"
Output: The meeting is on **Friday** and it is very **important**.

Return ONLY the refined text.

Text to refine:
{text}"""

