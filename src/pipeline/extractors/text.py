from pathlib import Path
import PyPDF2
from ebooklib import epub
import ebooklib
import docx
from typing import Tuple, Optional

def extract_text_content(file_path: Path, max_chars: int = 5000) -> str:
    """Reads the first N characters of a text file."""
    text = ""
    try:
        suffix = file_path.suffix.lower()
        if suffix == '.pdf':
            reader = PyPDF2.PdfReader(str(file_path))
            # First 5 pages or fewer
            for i in range(min(5, len(reader.pages))):
                text += reader.pages[i].extract_text() or ""
        elif suffix == '.epub':
            try:
                book = epub.read_epub(str(file_path))
                # Try to get text from document items
                count = 0
                for item in book.get_items_of_type(ebooklib.ITEM_DOCUMENT):
                    content = item.get_content().decode('utf-8', errors='ignore')
                    # Simple html strip (very rough, usually just need keywords)
                    # For better results use BeautifulSoup if needed, keeping it simple for now
                    text += content
                    count += 1
                    if count >= 3: break
            except:
                pass
        elif suffix == '.docx':
            doc = docx.Document(str(file_path))
            for para in doc.paragraphs[:50]:
                text += para.text + " "
        elif suffix == '.txt':
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                text = f.read(max_chars)
    except Exception as e:
        print(f"Text extraction failed for {file_path}: {e}")
    
    return text[:max_chars]

def extract_text_metadata(file_path: Path) -> Tuple[Optional[str], Optional[str]]:
    """Extract metadata from filename (for texts, internal metadata is often unreliable)."""
    # For MVP, we rely mostly on filename parsing for Text files 
    # unless we parse specific metadata fields from PDF/EPUB, which is flaky.
    # Filename fallback is most robust start.
    name = file_path.stem
    parts = name.split(' - ')
    author = None
    title = None
    
    if len(parts) >= 2:
        author = parts[0].strip()
        title = parts[1].strip()
    else:
        title = name.strip()
        
    return author, title
