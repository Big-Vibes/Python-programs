# Regular Expression, redex, re libary
import re

email = input("what's your email? ").strip()

# not official way or not the browser way
# if re.search (r"^\w+@(\w+\.)?\w+\.(com|edu|ng|gov|uk)$", email,re.IGNORECASE):

if re.search (r"^\w+@(\w+\.)?\w+\.(com|edu|ng|gov|uk)$", email,re.IGNORECASE):
    print("Valid")
else:
    print("Invalid")