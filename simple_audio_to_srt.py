
import whisper
import os
import sys
import warnings
import datetime

# Suppress warnings
warnings.filterwarnings("ignore")

# =================CONFIGURATION=================
# Default model. Options: "tiny", "base", "small", "medium", "large-v3"
DEFAULT_MODEL_SIZE = "large-v3"
# ===============================================

def cleanup_path(path):
    """
    Sanitizes path strings from terminal drag-and-drop.
    Removes quotes, whitespace, and unescapes spaces/parens.
    """
    if not path: return ""
    # Strip wrapping quotes and whitespace
    path = path.strip().strip("'").strip('"')
    # Unescape characters commonly escaped by terminal drag-and-drop
    path = path.replace(r'\ ', ' ').replace(r'\(', '(').replace(r'\)', ')')
    return path

def get_audio_file_path():
    """Prompt user for audio file path."""
    print("\nSelect Audio File:")
    print("-" * 50)
    print("  Paste the full path to your audio file (Drag & Drop)")
    print("-" * 50)

    while True:
        raw = input(f"Enter Path: ")
        path = cleanup_path(raw)
        
        if os.path.exists(path) and os.path.isfile(path):
            return path
        else:
            print("❌ Invalid file path. Please try again.")

def format_timestamp(seconds):
    """Converts seconds to SRT timestamp format: HH:MM:SS,mmm"""
    millis = int((seconds - int(seconds)) * 1000)
    seconds = int(seconds)
    minutes, seconds = divmod(seconds, 60)
    hours, minutes = divmod(minutes, 60)
    return f"{hours:02}:{minutes:02}:{seconds:02},{millis:03}"

def main():
    print("\n🎤 Simple Audio to SRT Converter")
    print("==================================================")

    # 1. Get Audio File
    audio_path = get_audio_file_path()
    if not audio_path:
        return
    
    # 2. Determine Output Path
    input_dir = os.path.dirname(audio_path)
    filename_no_ext = os.path.splitext(os.path.basename(audio_path))[0]
    output_srt_path = os.path.join(input_dir, f"{filename_no_ext}.srt")

    # 3. Whisper Transcription
    model_size = DEFAULT_MODEL_SIZE
    print(f"\n🎧 Loading Whisper Model ({model_size}) & Analyzing: {os.path.basename(audio_path)}")
    print("   (This may take a moment, especially on CPU...)")
    
    try:
        model = whisper.load_model(model_size)
        # Transcribe
        result = model.transcribe(audio_path, verbose=False, language="en", word_timestamps=False)
    except Exception as e:
        print(f"❌ ERROR during transcription: {e}")
        return

    # 4. Write SRT
    print("\n📝 TRANSCRIPTION COMPLETE. Creating SRT file...")
    
    srt_lines = []
    for i, seg in enumerate(result["segments"]):
        start_time = format_timestamp(seg["start"])
        end_time = format_timestamp(seg["end"])
        text = seg["text"].strip()

        srt_lines.append(f"{i + 1}")
        srt_lines.append(f"{start_time} --> {end_time}")
        srt_lines.append(text)
        srt_lines.append("") # Blank line after each segment
    
    try:
        with open(output_srt_path, "w", encoding='utf-8') as f:
            f.write("\n".join(srt_lines))
        print(f"✅ SRT file created: {output_srt_path}")
    except Exception as e:
        print(f"❌ Error writing SRT file: {e}")

if __name__ == "__main__":
    main()
