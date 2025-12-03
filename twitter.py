# to extract names using regex, 
import re

url = input("URL: ").strip()
matches = re.search(r"^https?://(?:www\.)?x\.com/([a-z0-9_]+)", url, re.IGNORECASE)
if matches:
    print(f"Username: ", matches.group(1))