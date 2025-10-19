import sys
from helper import *
import re

# Extract required varibles

# file string
file = sys.argv[-1]

# link pattern
expression = re.compile(r"(?:https?|ftp)?(?::\/\/)?(?:[\w-]+\.)+(?:[\w]+)(?:(?:\/[\w-]+)+)?")

# detect link
def detectLink(doc):
    # open file
    with open(doc, "r") as text:
        contents = text.read()

    # find links
    rawLinks = expression.findall(contents)
    links = ["".join(x) for x in rawLinks]

    # check link status code
    result = {
        "result": "There are {} links found in this document".format(len(links)),
        "data": []
    }
    for link in links:
        if "https://" in link or "http://" in link or "ftp://" in link:
            checkLink(link, result)
        else:
            newLink = "https://"+link
            checkLink(newLink, result)
    
    return result

print(detectLink(file))