import ollama
from ddgs import DDGS
from datetime import datetime

current_date = datetime.now().strftime("%Y-%m")

def get_news_articles(topic):
    print(f"Running DuckDuckGo news search for {topic}...")

    ddg_api = DDGS()
    results = ddg_api.text(f"{topic} {current_date}", max_results=5)
    if results:
        news_results = "\n\n".join([
            f"Title: {result['title']}\nURL: {result['href']}\nDescription: {result['body']}"
            for result in results
        ])
        print(news_results)
        return news_results
    else:
        return f"Could not find news results for {topic}."


def run_news_workflow(topic):
    # Step 1: Fetch news using DuckDuckGo
    raw_news = get_news_articles(topic)

    # Step 2: Process with Ollama
    prompt = f"""
    You are a professional editor. Rewrite and format the following news articles for publishing.
    Each news story should be in a separate section with proper formatting.

    News articles:
    {raw_news}
    """

    response = ollama.chat(
        model='qwen3:1.7b',
        messages=[
            {
                'role': 'user',
                'content': prompt,
            }
        ]
    )

    edited_news = response['message']['content']
    print("Final news article:")
    print(edited_news)
    return edited_news

if __name__ == "__main__":
    run_news_workflow("AI")
