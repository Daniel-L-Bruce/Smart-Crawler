def produce_html(urlOrder = list(), output_file="crawled_urls.html"):
    # Open a file to write the HTML content to
    with open(output_file, 'w') as f:
        # Write the basic HTML structure header
        f.write("<html><head><title>Crawled URLs</title></head><body>\n")
        # Write a header and start an unordered list
        f.write("<h1>Crawled URLs</h1>\n")
        f.write("<ul>\n")
        # Iterate through the list of URLs and write each as a list item with an image
        count = 0
        for url in urlOrder:
            count += 1
            f.write(f'<li>{url}</li>\n')
            f.write(f'  <img src="Crawler_{count}.png" alt="Screenshot of {url}" style="width:600px;"><br>\n')
        f.write("</ul>\n")
        f.write("</body></html>\n")
    print(f"HTML file '{output_file}' generated with crawled URLs.")