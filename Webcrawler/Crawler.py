from ClassifyUrl import classify_url
from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import requests

# Function to check if a URL points to a downloadable file so we can skip it for now
def is_download(url: str) -> bool:
    try:
        response = requests.head(url, allow_redirects=True, timeout=5)
        content_type = response.headers.get("Content-Type", "").lower()
        # Check for common download MIME types
        return any(keyword in content_type for keyword in [
            "application", "octet-stream", "zip", "pdf", "msword", "excel", "powerpoint"
        ])
    except Exception as e:
        print(f"Download check failed for {url}: {e}")
        return False


def extract_links_and_screenshot(url, screenshotName):
    # Create a set to hold unique links
    links = set()
    # Try and use playwright to extract links from the page
    try:
        # Use Playwright to fetch the page content
        with sync_playwright() as p:
            # Open a chromium browser and open a new page with the url
            browser = p.chromium.launch()
            page = browser.new_page()
            # Try to navigate to the URL and handle potential errors
            try:
                # Wait for the page to load and be idle before continuing to avoid playwright timing issues
                page.goto(url, wait_until="load")
                page.wait_for_load_state("networkidle")
            except Exception as e:
                print(f"Failed to load page {url}: {e}")
                browser.close()
                return links
            # Try and extract the html content
            try:
                # Get the html content of the page
                content = page.content()
            except Exception as e:
                print(f"Failed to get content from {url}: {e}")
                browser.close()
                return links
            # Use BeautifulSoup to parse the HTML and extract all anchor tags
            soup = BeautifulSoup(content, 'html.parser')
            for a_tag in soup.find_all('a', href=True):
                href = a_tag['href']
                full_url = urljoin(url, href)
                # Only add valid http/https links
                if full_url.startswith("http"):
                    links.add(full_url)
            # Try and take a screenshot of the page
            try:
                # Take a screenshot of the page
                page.screenshot(path= screenshotName, full_page=True)
            except Exception as e:
                print(f"Failed to take screenshot of {url}: {e}")
            # Close the browser after extraction
            browser.close()
    except Exception as e:
        print(f"Playwright error for {url}: {e}")
    # Return the list of unique links
    return links


def crawl(url, depth, max_depth, max_crawl, visited = set(), urlOrder = list()):
    # If the depth is greater than 
    if depth > max_depth or url in visited or len(visited) >= max_crawl:
        return
    
    # See the classification score for the URL to determine if we should crawl it
    score = classify_url(url)
    print(f"URL: {url} | Malicious Score: {score}")

    # If the URL is likely a download, skip it
    if is_download(url):
        print(f"Skipping download URL: {url}")
        return
    
    # If the URL is classified as safe, proceed with crawling
    if score < 0.8:
        # Add the url to the visited set and the order list
        visited.add(url)
        urlOrder.append(url)
        print("Crawling:", url)
        count = len(visited)
        screenshotName = "Crawler_" + str(count) + ".png"
        # Extract links from the current URL
        links = extract_links_and_screenshot(url, screenshotName)
        for link in links:
            crawl(link, depth + 1, max_depth, max_crawl, visited, urlOrder)
    
    return

    