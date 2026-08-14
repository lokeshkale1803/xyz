import yfinance as yf
import nltk
import pandas as pd
import plotext as plt
import requests
from nltk.sentiment.vader import SentimentIntensityAnalyzer
from rich.console import Console
from rich.table import Table
from rich.panel import Panel

# --- INITIALIZATION ---
# Ensure the lexicon is downloaded (handles the SSL issue we discussed)
import ssl
try:
    _create_unverified_https_context = ssl._create_unverified_context
except AttributeError:
    pass
else:
    ssl._create_default_https_context = _create_unverified_https_context

nltk.download('vader_lexicon', quiet=True)
sia = SentimentIntensityAnalyzer()
console = Console()

# --- DATA FUNCTIONS ---

def fetch_live_news():
    """Scrapes real headlines from CryptoPanic's public RSS feed."""
    url = "https://cryptopanic.com/news/rss/"
    try:
        response = requests.get(url, timeout=10)
        # Simple parsing for the RSS XML titles
        from xml.etree import ElementTree
        root = ElementTree.fromstring(response.content)
        headlines = [item.find('title').text for item in root.findall('.//item')[:8]]
        return headlines
    except Exception as e:
        return ["Could not fetch live news. Using offline samples."]
    
    
    

def get_market_data(ticker="BTC-USD"):
    """Fetches real price and history for plotting."""
    stock = yf.Ticker(ticker)
    hist = stock.history(period="7d", interval="1h")
    current_price = hist['Close'].iloc[-1]
    price_change = ((current_price - hist['Close'].iloc[0]) / hist['Close'].iloc[0]) * 100
    return hist['Close'], round(current_price, 2), round(price_change, 2)




def analyze_sentiment(headlines):
    """Processes text and returns scores."""
    scored_news = []
    total_score = 0
    for text in headlines:
        score = sia.polarity_scores(text)['compound']
        total_score += score
        sentiment = "[green]Bullish[/]" if score > 0.1 else "[red]Bearish[/]" if score < -0.1 else "[white]Neutral[/]"
        scored_news.append((text, sentiment))
    
    avg_score = total_score / len(headlines) if headlines else 0
    return scored_news, avg_score





# --- DISPLAY LOGIC ---

def run_dashboard():
    console.clear()
    console.print(Panel("[bold cyan]CRYPTO-TREND REAL-TIME TERMINAL[/]", expand=False))

    # 1. Fetch Data
    prices_series, current_p, change = get_market_data()
    headlines = fetch_live_news()
    scored_news, avg_sentiment = analyze_sentiment(headlines)

    # 2. Draw Price Chart in Terminal
    console.print("\n[bold yellow]7-Day Price Trend (BTC-USD):[/]")
    plt.clf()
    plt.plot(prices_series.values)
    plt.theme('dark')
    plt.title("Bitcoin 1-Hour Intervals")
    plt.show()
    
    
    
    
    

    # 3. Summary Table
    table = Table(show_header=True, header_style="bold magenta")
    table.add_column("Asset", width=12)
    table.add_column("Price", justify="right")
    table.add_column("24h Change", justify="right")
    table.add_column("Sentiment Index", justify="center")

    sentiment_label = "🔥 GREED" if avg_sentiment > 0.2 else "❄️ FEAR" if avg_sentiment < -0.2 else "⚖️ NEUTRAL"
    table.add_row("Bitcoin", f"${current_p}", f"{change}%", sentiment_label)
    console.print(table)






    # 4. News Headlines
    console.print("\n[bold]Live News Sentiment Analysis:[/]")
    for title, sent in scored_news:
        console.print(f"• {title[:75]}... -> {sent}")

if __name__ == "__main__":
    run_dashboard()