
import os
from html.parser import HTMLParser


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.div_count = 0
        self.link_count = 0
        self.heading_count = 0
        self.title_parts = []
        self.headings = []
        self._active_text = []

    def handle_starttag(self, tag, attrs):
        if tag == "div":
            self.div_count += 1
        elif tag == "a":
            self.link_count += 1
        elif tag in ("h1", "h2", "h3"):
            self.heading_count += 1

        if tag == "title":
            self._active_text.append((tag, self.title_parts))
        elif tag in ("h1", "h2", "h3"):
            parts = []
            self.headings.append(parts)
            self._active_text.append((tag, parts))

    def handle_endtag(self, tag):
        for index in range(len(self._active_text) - 1, -1, -1):
            if self._active_text[index][0] == tag:
                del self._active_text[index:]
                break

    def handle_data(self, data):
        for _, parts in self._active_text:
            parts.append(data)

# HTML file location
file_path = r"D:\mumbai job scraper\html\internshala.html"

# Check file exists
if not os.path.exists(file_path):
    print("HTML file not found!")
    exit()

# Read HTML
with open(file_path, "r", encoding="utf-8") as file:
    html = file.read()

# Parse HTML with Python's standard library.
parser = PageParser()
parser.feed(html)
parser.close()

title = " ".join(" ".join(parser.title_parts).split()) or "Not found"
headings = [" ".join(" ".join(parts).split()) for parts in parser.headings]

# Display basic information
print("HTML loaded successfully!")
print("Page title:", title)

print("Total divs:", parser.div_count)
print("Total links:", parser.link_count)
print("Total headings:", parser.heading_count)

# Display headings
print("\nPAGE HEADINGS")

for heading in headings:
    print(heading)
