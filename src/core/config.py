from pathlib import Path

# File Extensions
AUDIO_EXTENSIONS = {'.mp3', '.m4b', '.flac', '.ogg', '.wav', '.aiff'}
VIDEO_EXTENSIONS = {'.mp4', '.mkv', '.avi', '.mov', '.wmv', '.m4v'}
TEXT_EXTENSIONS = {'.pdf', '.epub', '.txt', '.docx', '.mobi', '.fb2'}
# We can distinguish music/audiobooks by initial folder or heuristic later, 
# for now they share extensions.

# Canonical Authors
CANONICAL_AUTHORS = [
    'Pushkin, Alexander', 'Dostoevsky, Fyodor', 'Flaubert, Gustave',
    'Tolstoy, Leo', 'Chekhov, Anton', 'Goethe, Johann', 'Shakespeare, William',
    'Hemingway, Ernest', 'Orwell, George', 'Dickens, Charles', 'Twain, Mark',
    'Austen, Jane', 'Kafka, Franz', 'Poe, Edgar Allan'
]

# Domain Keywords
DOMAIN_KEYWORDS_TEXT = {
    'Literature': ['novel', 'story', 'poem', 'verse', 'play', 'drama', 'fiction', 'literature'],
    'Philosophy': ['philosophy', 'ethics', 'ontology', 'metaphysics', 'logic', 'epistemology'],
    'Psychology': ['psychology', 'mind', 'cognition', 'behavior', 'therapy', 'counseling', 'psychoanalysis'],
    'History': ['history', 'war', 'biography', 'empire', 'revolution', 'ancient', 'medieval'],
    'Fantastica': ['fantasy', 'magic', 'sci-fi', 'space', 'adventure', 'dragon', 'alien', 'cyberpunk'],
    'Science': ['physics', 'chemistry', 'biology', 'research', 'mathematics', 'astronomy', 'science'],
    'Business': ['business', 'economics', 'marketing', 'management', 'finance', 'startup'],
    'Self-Help': ['motivation', 'success', 'habits', 'productivity', 'self-help']
}

DOMAIN_KEYWORDS_AUDIO = {
    'Literature': ['novel', 'story', 'poem', 'drama', 'fiction'],
    'Psychology': ['psychology', 'lecture', 'therapy', 'course'],
    'History': ['history', 'biography', 'memoir'],
    'Fantastica': ['fantasy', 'sci-fi', 'science fiction', 'space'],
    'Science': ['science', 'physics', 'lecture'],
    'Business': ['business', 'management']
}

DOMAIN_KEYWORDS_MUSIC = {
    'Classical': ['symphony', 'concerto', 'opera', 'sonata', 'adagio', 'allegro', 'orchestra', 'piano', 'violin'],
    'Jazz': ['jazz', 'bebop', 'swing', 'blues', 'improvisation', 'sax', 'trumpet'],
    'Rock': ['rock', 'metal', 'guitar', 'band', 'punk', 'alternative'],
    'Pop': ['pop', 'hits', 'chart', 'dance'],
    'Electronic': ['electronic', 'edm', 'house', 'techno', 'ambient', 'trance'],
    'Folk': ['folk', 'world', 'acoustic', 'traditional'],
    'Hip-Hop': ['rap', 'hip-hop', 'trap', 'beat'],
    'Soundtrack': ['soundtrack', 'score', 'theme', 'ost']
}

DOMAIN_KEYWORDS_VIDEO = {
    'Children': ['disney', 'pixar', 'animation', 'cartoon', 'kids', 'family', 'shrek', 'toy story', 'frozen', 'mickey'],
    'Action': ['action', 'thriller', 'adventure', 'war', 'spy', 'bond', 'marvel', 'dc', 'batman', 'superman'],
    'Comedy': ['comedy', 'sitcom', 'funny', 'humor', 'stand-up'],
    'Drama': ['drama', 'romance', 'love', 'emotional'],
    'Sci-Fi': ['sci-fi', 'space', 'alien', 'future', 'star wars', 'star trek'],
    'Documentary': ['documentary', 'nature', 'earth', 'history', 'science', 'biography'],
    'Classic': ['classic', 'black and white', '1940', '1950', '1960', 'hitchcock', 'western']
}
