import requests 
from bs4 import BeautifulSoup 
from datetime import datetime 
import time 
 
def scrape_quora(): 
    leads = [] 
    topics = ['Python-programming', 'Django', 'Flask-Web-Framework'] 
    headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'} 
    for topic in topics: 
        try: 
            url = f'https://www.quora.com/topic/{topic}' 
            response = requests.get(url, headers=headers, timeout=10) 
            soup = BeautifulSoup(response.content, 'html.parser') 
            questions = soup.find_all('a', href=lambda x: x and '/answer/' in x) 
            for q in questions[:10]: 
                leads.append({ 
                    'platform': 'Quora', 
                    'title': q.text.strip() if q.text else 'Question', 
                    'url': f'https://www.quora.com{q["href"]}', 
                    'author': 'unknown', 
                    'time': datetime.now().strftime('%%Y-%%m-%%d %%H:%%M'), 
                    'source_sub': topic 
                }) 
            time.sleep(2) 
        except Exception as e: 
            print(f"Error scraping Quora: {e}") 
    return leads 
