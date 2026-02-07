# Prerequisites

To run WishperFlow, you need the following software installed on your system:

## 1. Python
- **Version**: Python 3.8 or higher is required.
- **Download**: [python.org/downloads](https://www.python.org/downloads/)
- **Installation Note**: Ensure you check "Add Python to PATH" during installation.

## 2. FFmpeg
- WishperFlow uses audio processing libraries that require FFmpeg.
- **Windows**:
    - Download from [gyan.dev](https://www.gyan.dev/ffmpeg/builds/).
    - Extract the files and add the `bin` folder to your system's PATH environment variable.
    - *Alternatively, install via Winget:* `winget install ffmpeg`
- **Linux**: `sudo apt install ffmpeg`
- **Mac**: `brew install ffmpeg`

## 3. Microsoft Visual C++ Redistributable (Windows Only)
- Some Python libraries may require this if not already installed.
- **Download**: [learn.microsoft.com](https://learn.microsoft.com/en-us/cpp/windows/latest-supported-vc-redist)

## 4. Groq API Key
- You need a valid API key from [Groq Cloud](https://console.groq.com/).
- This key is used for the LLM-based text cleanup feature.
