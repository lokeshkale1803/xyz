from flask import Flask, render_template
import yfinance as yf                                   # this lib fetches live ddata
import nltk
import requests
import feedparser                                      #Live Stream: Python uses feedparser to "scrape" the latest news from those sites the moment they are posted.
from xml.etree import ElementTree
from nltk.sentiment.vader import SentimentIntensityAnalyzer
import ssl

# --- MAC SSL SYSTEM FIX ---
try:
    _create_unverified_https_context = ssl._create_unverified_context
except AttributeError:
    pass
else:
    ssl._create_default_https_context = _create_unverified_https_context

app = Flask(__name__)

# Initialize NLTK VADER
nltk.download('vader_lexicon', quiet=True)
sia = SentimentIntensityAnalyzer()

# --- DATA FETCHING HELPERS ---

def get_market_data(ticker="BTC-USD"):
    """Fetches real-time price and 24h change."""
    try:
        data = yf.Ticker(ticker)
        hist = data.history(period="2d")
        current_price = round(hist['Close'].iloc[-1], 2)
        price_change = round(((hist['Close'].iloc[-1] - hist['Open'].iloc[-1]) / hist['Open'].iloc[-1]) * 100, 2)
        return current_price, price_change
    except:
        return 0, 0

def fetch_indian_news():
    """Aggregates news from top Indian business and news outlets."""
    sources = {
        "NDTV Business": "https://feeds.feedburner.com/NDTV-Business",
        "Economic Times": "https://economictimes.indiatimes.com/markets/rssfeeds/1977021501.cms",
        "India Today": "https://www.indiatoday.in/rss/home"
        "CoinDesk:https://www.coindesk.com/"
    }
    
    aggregated_news = []
    for name, url in sources.items():
        try:
            feed = feedparser.parse(url)
            for entry in feed.entries[:4]:  # Get top 4 from each source
                aggregated_news.append({
                    'title': entry.title,
                    'link': entry.link,
                    'source': name,
                    'published': getattr(entry, 'published', 'Today')
                })
        except Exception as e:
            print(f"Error fetching {name}: {e}")
            
    return aggregated_news

# --- UPDATED ROUTES ---

@app.route('/')
@app.route('/home')
def index():
    price, change = get_market_data()
    return render_template('index.html', active_page='home', price=price, change=change)

@app.route('/bitcoin')
def bitcoin():
    price, change = get_market_data("BTC-USD")
    return render_template('index.html', active_page='bitcoin', price=price, change=change)

@app.route('/market')
def market():
    # Fetches Indian news specifically for the Market page
    indian_news = fetch_indian_news()
    assets = {
        'BTC': get_market_data("BTC-USD"),
        'ETH': get_market_data("ETH-USD"),
        'NIFTY 50': get_market_data("^NSEI") # Indian Market Index
    }
    return render_template('index.html', active_page='market', news=indian_news, assets=assets)

@app.route('/analysis')
def analysis():
    return render_template('index.html', active_page='analysis')

@app.route('/stats')
def stats():
    return render_template('index.html', active_page='stats')

if __name__ == '__main__':
    app.run(debug=True)