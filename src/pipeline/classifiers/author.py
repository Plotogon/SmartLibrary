from rapidfuzz import process, fuzz
from src.core.config import CANONICAL_AUTHORS

def normalize_author_name(author: str) -> str:
    """Matches author against canonical list."""
    if not author:
        return "Unknown Author"
        
    match = process.extractOne(author, CANONICAL_AUTHORS, scorer=fuzz.token_sort_ratio)
    if match:
        result, score, _ = match
        if score > 85: # High confidence
            return result
    
    return author.strip()
