# Simple Audio to SRT Converter

This script provides a streamlined, one-step solution to convert audio files into SRT subtitle files using OpenAI's Whisper model. It is designed to be user-friendly, supporting terminal drag-and-drop file selection.

## Features

- **Direct Audio-to-SRT**: No intermediate JSON files. One script handles transcription and formatting.
- **High Accuracy**: Uses the `large-v3` Whisper model by default for state-of-the-art accuracy.
- **Simple Interface**: Prompts for file input, sanitizes paths (handling terminal escape characters), and outputs the `.srt` in the same directory.

## Prerequisites

- **Python**: Version 3.8 - 3.12 is supported.
  > [!WARNING]
  > **Python 3.13 has not been tested** and may have compatibility issues with OpenAI Whisper.
  > If you encounter issues, please use a specific compatible version (like 3.12 or 3.11):
  > ```bash
  > # Example (if you have python 3.12 installed)
  > python3.12 simple_audio_to_srt.py
  >
  > # Or install via brew if needed (on Mac)
  > brew install python@3.11
  > ```

- **FFmpeg**: Must be installed on your system.
  - Mac: `brew install ffmpeg`
  - Windows: `choco install ffmpeg` or download binaries.
  - Linux: `sudo apt install ffmpeg`
- **Python Packages**:
  - `openai-whisper`

## Installation

1. Install the python dependencies:
   ```bash
   pip install -r requirements.txt
   ```
   *Alternatively: `pip install openai-whisper`*

2. Ensure `ffmpeg` is installed and accessible in your terminal.

## Model Auto-Download

The first time you run the script, it will **automatically download** the specified model (default: `large-v3`, approx 3GB) to your computer.
- You do NOT need to download it manually.
- It will be cached locally, so subsequent runs will be instant.


## Usage

1. Run the script:
   ```bash
   python simple_audio_to_srt.py
   ```
2. When prompted, drag and drop your audio file into the terminal window (or paste the full path) and press Enter.
3. The script will generate a `.srt` file with the same name as your audio file in the same directory.

## Configuration

### Changing the Model

By default, the script uses the `large-v3` model. This offers the best accuracy but is slower and requires more RAM/VRAM (approx 10GB VRAM or significant system RAM if running on CPU).

If you need a faster model or have limited hardware, you can change the `DEFAULT_MODEL_SIZE` variable near the top of the script:

```python
# =================CONFIGURATION=================
# Default model. Options: "tiny", "base", "small", "medium", "large-v3"
DEFAULT_MODEL_SIZE = "large-v3"  # Change this to "base" or "small" for speed
# ===============================================
```

### Model Options:

| Size | Parameters | Multilingual Model | Required VRAM | Relative Speed |
| --- | --- | --- | --- | --- |
| tiny | 39 M | `tiny` | ~1 GB | ~32x |
| base | 74 M | `base` | ~1 GB | ~16x |
| small | 244 M | `small` | ~2 GB | ~6x |
| medium | 769 M | `medium` | ~5 GB | ~2x |
| large | 1550 M | `large-v3` | ~10 GB | 1x |

*Note: The `large-v3` model is multilingual but this script defaults to strict English transcription. Only English-only models (e.g., `tiny.en`, `base.en`) are available for sizes below `large` if you want slightly better English performance with smaller models.*

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

