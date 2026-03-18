from pathlib import Path
from mutagen import File as AudioFile
from typing import Tuple, Optional

def extract_audio_metadata(file_path: Path) -> Tuple[Optional[str], Optional[str]]:
    """Extracts (author, title) from audio file tags."""
    author = None
    title = None
    try:
        audio = AudioFile(file_path)
        if audio and audio.tags:
            # MP3 / ID3
            if 'artist' in audio.tags:
                val = audio.tags['artist']
                author = val[0] if isinstance(val, list) else str(val)
            elif 'TPE1' in audio.tags: # ID3v2
                 val = audio.tags['TPE1']
                 author = val.text[0] if hasattr(val, 'text') else str(val)

            if 'title' in audio.tags:
                val = audio.tags['title']
                title = val[0] if isinstance(val, list) else str(val)
            elif 'TIT2' in audio.tags: # ID3v2
                val = audio.tags['TIT2']
                title = val.text[0] if hasattr(val, 'text') else str(val)
                
    except Exception:
        pass
    
    # Fallback to filename
    if not author or not title:
        name = file_path.stem
        # Common pattern: "Artist - Title" or "Track 01"
        parts = name.split(' - ')
        if len(parts) >= 2:
            author = author or parts[0].strip()
            title = title or parts[1].strip()
        else:
            # If completely unknown, we will let the pipeline handle it
            title = title or name.strip()
            
    return author, title
