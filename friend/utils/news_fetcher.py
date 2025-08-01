import requests

API_KEY = "da35d3ed4d7247d29ac85fdbe2bb866b"  # Replace with your key if needed

def get_daily_news():
    url = f"https://newsapi.org/v2/top-headlines?country=in&apiKey={API_KEY}"

    try:
        response = requests.get(url)
        response.raise_for_status()

        data = response.json()
        if data.get("status") != "ok":
            print(f"NewsAPI Error: {data.get('message')}")
            return []

        articles = data.get('articles', [])[:3]
        news_list = []

        for article in articles:
            news_list.append({
                "title": article.get('title', 'No title'),
                "summary": article.get('description', 'No description available.'),
                "url": article.get('url', '#')
            })

        return news_list

    except requests.exceptions.RequestException as e:
        print(f"Request error: {e}")
        return []
    except Exception as e:
        print(f"Unexpected error: {e}")
        return []
