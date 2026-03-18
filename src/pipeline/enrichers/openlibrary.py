import requests
from typing import Tuple, List, Optional

def query_openlibrary(title: str, author: Optional[str]) -> Tuple[Optional[str], List[str], Optional[int], str]:
    """
    Search OpenLibrary.
    Returns: (Canonical Author, Subjects, Year, Cover URL)
    """
    if not title:
        return author, [], None, ""
        
    url = "http://openlibrary.org/search.json"
    params = {"title": title, "limit": 1}
    if author:
        params["author"] = author

    try:
        resp = requests.get(url, params=params, timeout=5)
        if resp.status_code == 200:
            data = resp.json()
            if data.get('numFound', 0) > 0:
                book = data['docs'][0]
                
                # Canonical author
                found_author = author
                if 'author_name' in book and book['author_name']:
                    found_author = book['author_name'][0]
                
                # Subjects
                subjects = book.get('subject', [])
                
                # Year
                year = book.get('first_publish_year', None)
                
                # Cover
                cover_id = book.get('cover_i')
                cover_url = f"http://covers.openlibrary.org/b/id/{cover_id}-L.jpg" if cover_id else ""
                
                return found_author, subjects, year, cover_url
    except Exception as e:
        print(f"OpenLibrary API error: {e}")
        
    return author, [], None, ""
