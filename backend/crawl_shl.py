import requests
from bs4 import BeautifulSoup
import pandas as pd

BASE_URL = "https://www.shl.com"
CATALOG_URL = "https://www.shl.com/solutions/products/product-catalog/"

def crawl_catalog():
    response = requests.get(CATALOG_URL, timeout=30)
    soup = BeautifulSoup(response.text, "html.parser")

    assessments = []

    for a in soup.find_all("a", href=True):
        href = a["href"]

        if href.startswith("/solutions/products/") and "job-solutions" not in href:
            name = a.get_text(strip=True)
            if len(name) > 5:
                assessments.append({
                    "assessment_name": name,
                    "assessment_url": BASE_URL + href
                })

    df = pd.DataFrame(assessments).drop_duplicates()
    df.to_csv("../data/shl_assessments_raw.csv", index=False)

    print(f"Saved {len(df)} assessments")

if __name__ == "__main__":
    crawl_catalog()
