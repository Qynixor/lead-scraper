import feedparser 
from datetime import datetime, timedelta 
import time 
 
def scrape_twitter(): 
    leads = [] 
    nitter_instances = ['https://nitter.net', 'https://nitter.42l.fr'] 
    search_terms = ['django help', 'flask api', 'python bug', 'backend developer'] 
    for instance in nitter_instances: 
        for term in search_terms: 
            try: 
                url = f'{instance}/search/rss?q={term.replace(" ", "%%20")}' 
                feed = feedparser.parse(url) 
                for entry in feed.entries[:5]: 
                    published = datetime(*entry.published_parsed[:6]) 
                    if datetime.utcnow() - published > timedelta(hours=24): 
                        continue 
                    leads.append({ 
                        'platform': 'Twitter/X', 
                        'title': entry.title[:100], 
                        'url': entry.link, 
                        'author': entry.author if hasattr(entry, 'author') else 'unknown', 
                        'time': published.strftime('%%Y-%%m-%%d %%H:%%M'), 
                        'source_sub': f'#{term}' 
                    }) 
                time.sleep(2) 
            except Exception as e: 
                print(f"Error scraping Twitter: {e}") 
    return leads 
