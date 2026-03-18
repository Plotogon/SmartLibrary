import os
from pathlib import Path
from typing import List, Set, Dict, Tuple
from src.core.config import AUDIO_EXTENSIONS, TEXT_EXTENSIONS, VIDEO_EXTENSIONS

def scan_files(root_path: Path, extensions: Set[str]) -> List[Path]:
    """Recursively find files with specific extensions."""
    files = []
    try:
        for dirpath, _, filenames in os.walk(root_path):
            for fname in filenames:
                if any(fname.lower().endswith(ext) for ext in extensions):
                    files.append(Path(dirpath) / fname)
    except Exception as e:
        print(f"Error scanning {root_path}: {e}")
    return files

def scan_library(root_path: Path) -> Tuple[Dict[str, List[Path]], int]:
    """
    Optimized scan: Walk once, categorize all extensions.
    Returns: ({'audio': [], 'text': [], 'video': []}, dirs_count)
    """
    results = {
        'audio': [],
        'text': [],
        'video': []
    }
    dirs_count = 0
    
    try:
        for dirpath, dirs, filenames in os.walk(root_path):
            dirs_count += 1
            for fname in filenames:
                lower = fname.lower()
                path = Path(dirpath) / fname
                
                # Check Audio
                if any(lower.endswith(ext) for ext in AUDIO_EXTENSIONS):
                    results['audio'].append(path)
                    continue
                    
                # Check Video
                if any(lower.endswith(ext) for ext in VIDEO_EXTENSIONS):
                    results['video'].append(path)
                    continue
                    
                # Check Text
                if any(lower.endswith(ext) for ext in TEXT_EXTENSIONS):
                    results['text'].append(path)
                    continue
                    
    except Exception as e:
        print(f"Error scanning {root_path}: {e}")
        
    return results, dirs_count
