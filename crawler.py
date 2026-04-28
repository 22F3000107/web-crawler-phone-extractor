import requests
import re
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
from collections import deque
import time

PHONE_REGEX = r'(?:\+?\d{1,3}[\s\-]?)?\d{10}'

def extract_phone_numbers(text):
    return re.findall(PHONE_REGEX, text)

def get_links(html, base_url):
    soup = BeautifulSoup(html, "html.parser")
    links = set()

    for a in soup.find_all("a", href=True):
        full_url = urljoin(base_url, a["href"])
        links.add(full_url)

    return links

def is_same_domain(base, new):
    return urlparse(base).netloc.replace("www.", "") == \
           urlparse(new).netloc.replace("www.", "")

def crawl(start_url, max_pages=10):
    visited = set()
    queue = deque([start_url])
    phone_numbers = set()

    while queue and len(visited) < max_pages:
        current_url = queue.popleft()

        if current_url in visited:
            continue

        print(f"Visiting: {current_url}")
        visited.add(current_url)

        try:
            headers = {"User-Agent": "Mozilla/5.0"}
            response = requests.get(current_url, headers=headers, timeout=5)
            content_type = response.headers.get("Content-Type", "")
            if "text/html" not in content_type:
                     continue

            if response.status_code != 200:
                   continue
            
            html = response.text

            # Extract phone numbers
            numbers = extract_phone_numbers(html)
            for num in numbers:
                normalized = normalize(num)
                if normalized:
                   phone_numbers.add(normalized)

            # Extract links
            links = get_links(html, current_url)

            for link in links:
                if is_same_domain(start_url, link) and link not in visited and link not in queue:
                    queue.append(link)

            time.sleep(0.5)

        except Exception as e:
            print(f"Skipping {current_url}: {e}")

    return phone_numbers

def normalize(number):
    digits = re.sub(r'\D', '', number)

    # Only keep valid 10-digit numbers
    if len(digits) == 10:
        return "+91" + digits

    # Handle numbers with country code
    if len(digits) == 12 and digits.startswith("91"):
        return "+" + digits

    return None

if __name__ == "__main__":
    # start_url = "https://books.toscrape.com/"  # better test site
    # start_url = "https://www.indiabix.com/"
    start_url = "https://www.w3schools.com/html/html_forms.asp"
    result = crawl(start_url)

    print("\nUnique Phone Numbers Found:")
    print(list(result))   