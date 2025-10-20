from Screenshoter import screenshot_page
from Crawler import crawl
from HtmlProducer import produce_html
import os
from ClassifyUrl import classify_url


def main():
    print("Please enter a starting URL for crawling: ")
    url = input().strip()
    visited_urls = set()
    url_order = list()

    print("Please enter a maximum crawl depth (e.g. 2): ")
    max_depth = -1
    while max_depth < 0:
        try:
            max_depth = int(input().strip())
        except ValueError:
            print("Invalid input. Please enter a non-negative integer for maximum crawl depth:")

    print("Please enter a maximum crawl number (How many urls to visit max, e.g. 15): ")
    max_crawl = -1
    while max_crawl < 1:
        try:
            max_crawl = int(input().strip())
        except ValueError:
            print("Invalid input. Please enter a positive integer for maximum crawl number:")
    
    crawl(url, 0, max_depth, max_crawl, visited=visited_urls, urlOrder=url_order)
    print("Crawling complete. Screenshots saved in the current directory.")
    produce_html(url_order, output_file="crawled_urls.html")
    print("Process complete. HTML file generated.")

if __name__ == "__main__":
    main()
