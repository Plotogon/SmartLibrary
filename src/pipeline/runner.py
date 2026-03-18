import threading
from pathlib import Path
from src.core.types import MediaType, UnifiedMetadata
from src.core.db import DatabaseManager
from src.core.stats import stats
from src.pipeline.scanner import scan_files, scan_library
from src.pipeline.extractors.audio import extract_audio_metadata
from src.pipeline.extractors.text import extract_text_content, extract_text_metadata
from src.pipeline.classifiers.author import normalize_author_name
from src.pipeline.classifiers.domain import classify_domain_subgenre
from src.pipeline.enrichers.openlibrary import query_openlibrary
from src.pipeline.enrichers.openlibrary import query_openlibrary
from src.pipeline.organizer import organize_file
from src.core.config import AUDIO_EXTENSIONS, TEXT_EXTENSIONS, VIDEO_EXTENSIONS

class PipelineRunner:
    def __init__(self):
        self.db = DatabaseManager()
        
    def start_scan(self, scan_path: str, dest_path: str, dry_run: bool):
        if stats.is_running:
            return False
            
        stats.reset()
        stats.is_running = True
        
        thread = threading.Thread(
            target=self._run_pipeline, 
            args=(Path(scan_path), Path(dest_path), dry_run)
        )
        thread.start()
        return True
        
    def _run_pipeline(self, root_scan: Path, root_dest: Path, dry_run: bool):
        try:
            stats.current_action = "Scanning files..."
            
            # Optimized Scan
            scan_results, dirs_count = scan_library(root_scan)
            stats.dirs_scanned = dirs_count
            
            all_files = []
            
            # Text
            for f in scan_results['text']:
                all_files.append((f, MediaType.TEXT))
                
            # Audio (Split Music/Audiobook)
            for f in scan_results['audio']:
                mtype = MediaType.MUSIC if 'Music' in str(f) else MediaType.AUDIOBOOK
                all_files.append((f, mtype))

            # Video
            for f in scan_results['video']:
                all_files.append((f, MediaType.VIDEO))
                
            stats.total_scanned = len(all_files)
            
            for file_path, media_type in all_files:
                if not stats.is_running: break # Cancelled?
                
                stats.current_action = f"Processing {file_path.name}"
                self._process_item(file_path, media_type, root_dest, dry_run)
                stats.processed_count += 1
                
        except Exception as e:
            stats.errors_count += 1
            print(f"Pipeline crashed: {e}")
        finally:
            stats.is_running = False
            stats.current_action = "Done"

    def _process_item(self, file_path: Path, media_type: MediaType, dest_root: Path, dry_run: bool):
        try:
            text_content = ""
            author, title = None, None
            
            if media_type == MediaType.TEXT:
                text_content = extract_text_content(file_path, max_chars=1000)
                author, title = extract_text_metadata(file_path)
            else:
                author, title = extract_audio_metadata(file_path)
                
            author = normalize_author_name(author)
            if not title: title = file_path.stem
            
            subjects = []
            year = None
            cover_url = ""
            source = "Local"
            
            if media_type not in [MediaType.MUSIC, MediaType.VIDEO]:
                 can_auth, subs, y, cov = query_openlibrary(title, author)
                 if can_auth: author = can_auth
                 if subs: subjects = subs
                 if y: year = y
                 if cov: cover_url = cov
                 if subs: source = "OpenLibrary"

            domain, subgenre = classify_domain_subgenre(media_type, title, author, text_content, subjects)
            
            cat_folder = f"{media_type.value}s"
            
            # Organizer returns (path, created_dir)
            final_path, created = organize_file(file_path, dest_root, cat_folder, domain, subgenre, author, title, dry_run)
            
            if not dry_run:
                stats.moved_count += 1
                if created: stats.dirs_created += 1
            
            stats.by_type[media_type.value] += 1
            
            meta = UnifiedMetadata(
                title=title, author_artist=author, domain=domain, subgenre=subgenre,
                year=year, cover_url=cover_url, source=source, confidence=1.0
            )
            self.db.add_media_item(media_type, meta, file_path.suffix, str(final_path))
            
        except Exception as e:
            stats.errors_count += 1
            print(f"Error processing {file_path}: {e}")

runner = PipelineRunner()
