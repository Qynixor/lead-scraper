from flask import Flask, render_template, jsonify, request
from datetime import datetime
import csv
import os
from scrapers.reddit import scrape_reddit
from scrapers.stackoverflow import scrape_stackoverflow

from scrapers.twitter import scrape_twitter
from scrapers.quora import scrape_quora

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-here'

leads_cache = []
last_scrape = None

def run_all_scrapers():
    print("Starting scrape...")
    all_leads = []
    print("Scraping Reddit...")
    all_leads.extend(scrape_reddit())
    print("Scraping Stack Overflow...")
    all_leads.extend(scrape_stackoverflow())
   
    print("Scraping Twitter...")
    all_leads.extend(scrape_twitter())
    print("Scraping Quora...")
    all_leads.extend(scrape_quora())
    print(f"Total leads found: {len(all_leads)}")
    return all_leads

def save_to_csv(leads, filename='leads.csv'):
    if leads:
        with open(filename, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=leads[0].keys())
            writer.writeheader()
            writer.writerows(leads)

@app.route('/')
def dashboard():
    return render_template('dashboard.html', leads=leads_cache[:50], last_scrape=last_scrape)

@app.route('/scrape')
def scrape():
    global leads_cache, last_scrape
    leads_cache = run_all_scrapers()
    last_scrape = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    save_to_csv(leads_cache)
    return jsonify({'status': 'success', 'count': len(leads_cache)})

@app.route('/export')
def export():
    if not leads_cache:
        return jsonify({'error': 'No leads found. Run scrape first.'})
    save_to_csv(leads_cache)
    return jsonify({'status': 'success', 'message': 'CSV exported as leads.csv'})

@app.route('/filter')
def filter_leads():
    platform = request.args.get('platform', '')
    keyword = request.args.get('keyword', '').lower()
    filtered = leads_cache
    if platform:
        filtered = [l for l in filtered if l.get('platform') == platform]
    if keyword:
        filtered = [l for l in filtered if keyword in l.get('title', '').lower()]
    return jsonify({'count': len(filtered), 'leads': filtered[:50]})

@app.route('/stats')
def stats():
    if not leads_cache:
        return jsonify({'error': 'No data available'})
    platforms = {}
    for lead in leads_cache:
        p = lead.get('platform', 'Unknown')
        platforms[p] = platforms.get(p, 0) + 1
    return jsonify({'total': len(leads_cache), 'platforms': platforms, 'last_scrape': last_scrape})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)