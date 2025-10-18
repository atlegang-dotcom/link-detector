import sys
from urllib.request import *
from urllib.error import *
import re

# Extract required varibles

# file string
file = sys.argv[-1]

# link pattern
expression = re.compile(r"((?:https?)(?::\/\/)(?:[\w-]+\.)+(?:[\w]+)(?:(?:\/[\w-]+)+)?)")

# detect link
def detectLink(doc):
    # open file
    with open(doc, "r") as text:
        contents = text.read()

    # find links
    rawLinks = expression.findall(contents)
    links = ["".join(x) for x in rawLinks]

    # check link status code
    
    return links

print(detectLink(file))