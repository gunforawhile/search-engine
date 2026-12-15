from exa_py import Exa
from dotenv import load_dotenv
import os

load_dotenv()  # loads .env file

#own API Key
exa = Exa(api_key=os.getenv("EXA_API_KEY"))

query = input("Search here: ")

# For normal search
# response = exa.search(
#     query,
#     num_results=5,
#     #type='auto',
#     start_published_date='2026-01-01',
#     include_domains=['www.tiktok.com'],
# )

#types of searches: fast, lite, instant
results_fast = exa.search(query, type="fast", num_results=5)
results_lite = exa.search(query, type="lite", num_results=5)
results_instant = exa.search(query, type="instant", num_results=5)

all_results = results_fast.results + results_lite.results + results_instant.results

#make results neater
for result in all_results:
    print(f"Title: {result.title}")
    print(f"URL: {result.url}")
    print()

#-------------------------------------------
# Summary of the results

# Combine short text snippets only
texts = []
for r in all_results:
    if hasattr(r, "text") and r.text:
        texts.append(r.text)

# Join and trim to avoid 100k limit
combined_text = "\n".join(texts)
combined_text = combined_text[:95000]

# Summarise safely
summary = exa.answer(
    query=f"Summarise this information:\n{combined_text}"
)

print(summary)
