from dataclasses import dataclass
from enum import Enum
from typing import List, Optional

class MediaType(str, Enum):
    AUDIOBOOK = "Audiobook"
    MUSIC = "Music"
    TEXT = "Text"
    VIDEO = "Video"
    UNKNOWN = "Unknown"

@dataclass
class UnifiedMetadata:
    title: str
    author_artist: str
    domain: str = "Other"
    subgenre: str = "General"
    year: Optional[int] = None
    cover_url: str = ""
    source: str = "Local"
    confidence: float = 0.0

@dataclass
class MediaItem:
    path: str
    filename: str
    extension: str
    media_type: MediaType
    metadata: UnifiedMetadata
