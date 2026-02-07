# WishperFlow

WishperFlow is a powerful Voice-to-Text application that uses Groq's LLM to clean up and format transcribed text in real-time. It runs in the system tray and allows you to dictate text into any application.

## Features

- **Voice to Text**: High-accuracy transcription using Whisper.
- **AI Cleanup**: Automatically cleans up "ums", "ahs", and fixes grammar using Groq LLM while preserving your unique voice.
- **Context Awareness**: Detects the active window context (e.g., coding in VS Code, writing an email) to format text appropriately.
- **Voice Shortcuts**: Create custom voice commands to paste frequently used text snippets.
- **System Tray**: Runs quietly in the background with a system tray icon for easy control.
- **Customizable**: Configure hotkeys and recording modes (Toggle vs Hold).

## Prerequisites

Before running WishperFlow, ensure you have the necessary software installed. See [PREREQUISITES.md](PREREQUISITES.md) for details.

## Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/yourusername/wishper-flow.git
    cd wishper-flow
    ```

2.  **Create a virtual environment (optional but recommended):**
    ```bash
    python -m venv venv
    # Windows
    venv\Scripts\activate
    # Linux/Mac
    source venv/bin/activate
    ```

3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Configuration:**
    - Create a `.env` file in the project root.
    - Add your Groq API key:
      ```env
      GROQ_API_KEY=your_groq_api_key_here
      ```

## Usage

1.  **Run the application:**
    ```bash
    python main.py
    ```
    *Alternatively, run `WishperFlow.bat` or `WishperFlow.vbs` on Windows.*

2.  **Recording:**
    - **Hold Mode (Default)**: Hold `Ctrl + Win` to record, release to transcribe and paste.
    - **Toggle Mode**: Press `Ctrl + Win` to start/stop recording.
    - *Mode can be changed in `config.py`.*

3.  **System Tray:**
    - Right-click the tray icon to access **Settings** or **Exit**.
    - Icon colors indicate status:
        - 🟢 **Green**: Ready
        - 🔴 **Red**: Recording
        - 🔵 **Blue**: Processing/Transcribing

## Contributing

Pull requests are welcome. For major changes, please open an issue first to discuss what you would like to change.

## License

[MIT](https://choosealicense.com/licenses/mit/)
