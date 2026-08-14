
import request

query="artificial Intillegence"
api=""


url = f"https://newsapi.org/v2/everything?q={query}&from=2025-02-08&sortBy=publishedAt&apiKey=API_KEY"

print(url)
r= request.get(url)

data=r.json()