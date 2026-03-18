from dataclasses import dataclass, field
from typing import Dict

@dataclass
class ScanStatistics:
    total_scanned: int = 0
    processed_count: int = 0
    moved_count: int = 0
    errors_count: int = 0
    dirs_created: int = 0
    dirs_scanned: int = 0
    
    # By Type
    by_type: Dict[str, int] = field(default_factory=lambda: {
        "Audiobook": 0, "Music": 0, "Text": 0, "Video": 0
    })
    
    # Status
    is_running: bool = False
    current_action: str = "Idle"
    
    def reset(self):
        self.total_scanned = 0
        self.processed_count = 0
        self.moved_count = 0
        self.errors_count = 0
        self.dirs_created = 0
        self.dirs_scanned = 0
        self.by_type = {"Audiobook": 0, "Music": 0, "Text": 0, "Video": 0}
        self.is_running = False
        self.current_action = "Idle"

# Global singleton for simplicity in this MVP
stats = ScanStatistics()
