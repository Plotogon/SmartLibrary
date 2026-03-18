import shutil
from pathlib import Path
import logging

def organize_file(
    src_path: Path, 
    dest_root: Path, 
    category: str, 
    domain: str, 
    subgenre: str, 
    author_artist: str, 
    title: str, 
    dry_run: bool = True
) -> tuple[Path, bool]:
    """
    Moves file to {dest_root}/{category}/{domain}/{subgenre}/{author}/{title}/{filename}
    Returns (Destination Path, created_new_dir_boolean)
    """
    created_dir = False
    # Sanitize path components
    def clean(s): 
        return "".join([c for c in s if c.isalnum() or c in " ._-()"]).strip()
        
    category = clean(category)
    domain = clean(domain)
    subgenre = clean(subgenre)
    author_artist = clean(author_artist)
    title = clean(title)
    
    # Construct category path
    # Example: Media/Audiobooks/Literature/Prose/Dostoevsky/Crime/file.mp3
    dest_dir = dest_root / category / domain / subgenre / author_artist / title
    dest_file = dest_dir / src_path.name
    
    if dry_run:
        logging.info(f"[DRY-RUN] Move: '{src_path}' -> '{dest_file}'")
    else:
        try:
            if not dest_dir.exists():
                dest_dir.mkdir(parents=True, exist_ok=True)
                created_dir = True
            
            if src_path.resolve() != dest_file.resolve():
                shutil.move(str(src_path), str(dest_file))
            logging.info(f"[MOVED] '{src_path}' -> '{dest_file}'")
        except Exception as e:
            logging.error(f"[ERROR] Moving '{src_path}' failed: {e}")
            raise e
            
    return dest_file, created_dir
