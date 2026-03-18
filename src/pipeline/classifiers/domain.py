from typing import List, Tuple, Dict
from src.core.config import DOMAIN_KEYWORDS_TEXT, DOMAIN_KEYWORDS_AUDIO, DOMAIN_KEYWORDS_MUSIC, DOMAIN_KEYWORDS_VIDEO, CANONICAL_AUTHORS
from src.core.types import MediaType

def classify_domain_subgenre(
    media_type: MediaType, 
    title: str, 
    author_artist: str, 
    text_content: str = "",
    external_subjects: List[str] = []
) -> Tuple[str, str]:
    """
    Determines Domain and Subgenre based on all available signals.
    """
    title_lower = title.lower() if title else ""
    content_lower = text_content.lower() if text_content else ""
    # Combine signals
    signals = [title_lower, content_lower] + [s.lower() for s in external_subjects]
    full_text = " ".join(signals)

    domain = "Other"
    subgenre = "General"
    
    # 1. Select Keyword Set
    keywords_map = {}
    if media_type == MediaType.TEXT:
        keywords_map = DOMAIN_KEYWORDS_TEXT
    elif media_type == MediaType.AUDIOBOOK:
        keywords_map = DOMAIN_KEYWORDS_AUDIO
    elif media_type == MediaType.MUSIC:
        keywords_map = DOMAIN_KEYWORDS_MUSIC
    elif media_type == MediaType.VIDEO:
        keywords_map = DOMAIN_KEYWORDS_VIDEO
        
    # 2. Canonical Author Rule (Literature override)
    if (media_type in [MediaType.TEXT, MediaType.AUDIOBOOK] and 
        author_artist in CANONICAL_AUTHORS):
        return "Literature", _refine_literature_subgenre(full_text)

    # 3. Keyword Scoring
    best_score = 0
    best_domain = "Other"
    
    for dom, kws in keywords_map.items():
        score = 0
        for kw in kws:
            if kw in full_text:
                score += 1
        if score > best_score:
            best_score = score
            best_domain = dom
            
    if best_score > 0:
        domain = best_domain
        # Refine subgenre based on domain specific rules
        subgenre = _refine_subgenre(domain, full_text, media_type)
        
    return domain, subgenre

def _refine_literature_subgenre(text: str) -> str:
    if any(k in text for k in ['poem', 'verse', 'sonnet', 'lyric']):
        return "Poetry"
    if any(k in text for k in ['play', 'drama', 'theatre']):
        return "Drama"
    return "Prose"

def _refine_subgenre(domain: str, text: str, media_type: MediaType) -> str:
    if media_type == MediaType.VIDEO:
        # For Video, domain is usually the main Category (e.g. "Action").
        # Detailed subgenres could be added here if needed.
        if "animation" in text or "cartoon" in text: return "Animation"
        return "General"

    if media_type == MediaType.MUSIC:
        # Music subgenres (simplified)
        if domain == 'Classical':
            if 'symphony' in text: return 'Symphony'
            if 'opera' in text: return 'Opera'
            if 'concerto' in text: return 'Concerto'
    
    # Text/Audio Logic
    if domain == "Psychology":
        if "lecture" in text: return "Lectures"
        if "therapy" in text: return "Clinical"
    if domain == "History":
        if "biography" in text or "memoir" in text: return "Biography"
    if domain == "Fantastica":
        if "sci-fi" in text or "space" in text: return "Sci-Fi"
        if "fantasy" in text or "magic" in text: return "Fantasy"
        
    return "General"
