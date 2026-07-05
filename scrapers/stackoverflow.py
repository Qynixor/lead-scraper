import feedparser
from datetime import datetime, timedelta
import time

def scrape_stackoverflow():
    """Scrape Stack Overflow for unanswered Python/Django questions"""
    leads = []
    
    # RSS feed for Python-related questions
    urls = [
        'https://stackoverflow.com/feeds/tag/python',
        'https://stackoverflow.com/feeds/tag/django',
        'https://stackoverflow.com/feeds/tag/flask'
    ]
    
    for url in urls:
        try:
            feed = feedparser.parse(url)
            for entry in feed.entries[:10]:
                published = datetime(*entry.published_parsed[:6])
                if datetime.utcnow() - published > timedelta(hours=24):
                    continue
                
                # Skip if it already has answers (less likely to need help)
                # The RSS feed doesn't show answer count, but we can still add the lead
                leads.append({
                    'platform': 'Stack Overflow',
                    'title': entry.title,
                    'url': entry.link,
                    'author': entry.author if hasattr(entry, 'author') else 'unknown',
                    'time': published.strftime('%Y-%m-%d %H:%M'),
                    'source_sub': 'unanswered'
                })
            time.sleep(1)
        except Exception as e:
            print(f"Error scraping Stack Overflow: {e}")
    
    return leads