import requests 
from datetime import datetime, timedelta 
 
def scrape_github(): 
    leads = [] 
    query = 'label:"help wanted" +label:"good first issue" language:python' 
    try: 
        response = requests.get(url, headers={'User-Agent': 'LeadScraper/1.0'}) 
        if response.status_code == 200: 
            data = response.json() 
            for item in data.get('items', [])[:20]: 
                created = datetime.fromisoformat(item['created_at'].replace('Z', '+00:00')) 
                if datetime.utcnow() - created > timedelta(hours=48): 
                    continue 
                leads.append({ 
                    'platform': 'GitHub Issues', 
                    'title': item['title'], 
                    'url': item['html_url'], 
                    'author': item['user']['login'], 
                    'time': created.strftime('%%Y-%%m-%%d %%H:%%M'), 
                    'source_sub': item['repository_url'].split('/')[-1] 
                }) 
    except Exception as e: 
        print(f"Error scraping GitHub: {e}") 
    return leads 
