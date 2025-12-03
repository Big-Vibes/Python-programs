# Regular Expression, to automate username if it match the rexes, To clean data
'''
import re

name = input("What's your name? ").strip()
matches = re.search(r"^(.+), *(.+)$", name)
if matches:
    # last, first = matches.groups()
    # name = f"{first} {last}"

    # or
    name = matches.group(2) + " " + matches.group(1)
print(f"Hello, {name}")
'''
import re

name = input("What's your name? ").strip()
if matches := re.search(r"^(.+), *(.+)$", name):
    name = matches.group(2) + " " + matches.group(1)
print(f"Hello, {name}")