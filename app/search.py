from tavily import TavilyClient
from dotenv import load_dotenv
import os

load_dotenv()

tavily = TavilyClient(
    api_key=os.getenv("TAVILY_API_KEY")
)

query = "easy chicken rice recipe"

results = tavily.search(
    query=query,
    max_results=3
)

print("\n🔎 Search results:\n")

for result in results["results"]:
    print("Title:", result["title"])
    print("URL:", result["url"])
    print("Content:", result["content"][:300])
    print("-" * 50)