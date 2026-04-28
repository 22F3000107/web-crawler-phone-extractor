# Web Crawler for Phone Number Extraction

## 📌 Problem Statement

Given a website URL, crawl all accessible pages within the same domain and extract all phone numbers present in the content. Return a list of unique phone numbers, normalized into a consistent format.

---

## 🚀 Approach

### 1. Crawling Strategy

* Used **Breadth-First Search (BFS)** to traverse pages.
* Maintains:

  * `visited` set → avoids revisiting pages
  * `queue` → manages crawl order

### 2. Domain Restriction

* Only crawls URLs belonging to the same domain.
* Ensures external links are ignored.

### 3. Phone Number Extraction

* Used **Regular Expressions (regex)** to extract phone-like patterns.
* Pattern supports:

  * Optional country code
  * Standard 10-digit numbers

### 4. Normalization

* Removed non-digit characters
* Converted numbers into:

  * `+91XXXXXXXXXX` format (for 10-digit numbers)
  * `+91XXXXXXXXXX` (if already contains country code)

### 5. Deduplication

* Used a `set` to store unique phone numbers.

### 6. Error Handling

* Handles:

  * Network errors
  * Invalid URLs
  * Non-200 responses

### 7. Performance Controls

* Limited crawl using `max_pages`
* Added small delay between requests to avoid overloading servers

---

## Tech Stack

* Python 3
* requests
* BeautifulSoup4
* re (regex)
* urllib

---

## ▶️ How to Run

```bash
# Create virtual environment (optional but recommended)
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run the crawler
python crawler.py
```

---

## 📂 Project Structure

```
crawler/
│
├── crawler.py
├── requirements.txt
└── README.md
```

---

##  Assumptions

* Only static HTML content is processed
* Focus is on standard phone number formats (primarily Indian format)

---

##  Limitations

* Does not handle JavaScript-rendered content
* Regex-based extraction may miss edge cases or rare formats
* Some websites may block crawling requests

---

##  Future Improvements

* Use `phonenumbers` library for more accurate parsing
* Use Selenium or Playwright for dynamic websites
* Add multithreading for faster crawling
* Respect `robots.txt` rules
* Add depth-based crawling control

---

##  Conclusion

The crawler successfully:

* Traverses pages within the same domain
* Extracts and normalizes phone numbers
* Handles real-world edge cases like broken links and missing data
