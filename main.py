import requests
import os

url = "https://news.ycombinator.com"

response = requests.get(url)

new_content = response.text

if os.path.exists("website.txt"):

    with open("website.txt", "r", encoding="utf-8") as file:
        old_content = file.read()

    if old_content != new_content:
        print("Website changed!")

    else:
        print("No changes detected.")

else:
    print("No previous version found.")

with open("website.txt", "w", encoding="utf-8") as file:
    file.write(new_content)