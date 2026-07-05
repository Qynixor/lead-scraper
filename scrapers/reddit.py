import feedparser
from datetime import datetime, timedelta
import time

def scrape_reddit():
    """Scrape Reddit using RSS feeds (no API key needed)"""
    leads = []
    
    # MORE subreddits where people ask for coding help
    subreddits = [
        'Django', 'flask', 'learnpython', 'Python', 
        'webdev', 'programming', 'webdevelopment', 
        'sideproject', 'freelance'
    ]
    
    # Keywords to find people who NEED help
    keywords = [
        'django', 'flask', 'api', 'backend', 'python',
        'fix', 'bug', 'help', 'urgent', 'error',
        'crash', 'deploy', 'database', 'migration'
    ]
    
    # Words that mean they are SELLING (SKIP these)
    selling_keywords = [
        'for hire', 'available now', 'offering services', 
        'i help people', 'i will research', 'selling', 'commissions'
    ]
    
    for sub in subreddits:
        try:
            url = f'https://www.reddit.com/r/{sub}/new.rss'
            feed = feedparser.parse(url)
            
            for entry in feed.entries[:20]:
                # Look back 48 hours (instead of 24)
                published = datetime(*entry.published_parsed[:6])
                if datetime.utcnow() - published > timedelta(hours=48):
                    continue
                
                title = entry.title.lower()
                
                # SKIP sellers
                if any(word in title for word in selling_keywords):
                    continue
                
                # KEEP if it matches our keywords
                if any(kw in title for kw in keywords):
                    leads.append({
                        'platform': 'Reddit',
                        'title': entry.title,
                        'url': entry.link,
                        'author': entry.author if hasattr(entry, 'author') else 'unknown',
                        'time': published.strftime('%Y-%m-%d %H:%M'),
                        'source_sub': f'r/{sub}'
                    })
                    print(f"✅ Found lead: {entry.title[:50]}...")
            time.sleep(1)
        except Exception as e:
            print(f"Error scraping r/{sub}: {e}")
    
    return leads