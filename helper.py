from urllib.request import *
from urllib.error import *
import re


# link pattern
expression = re.compile(r"(?:https?|ftp)?(?::\/\/)?(?:[\w-]+\.)+(?:[\w]+)(?:(?:\/[\w-]+)+)?")

# link validation
def checkLink(url, result):
    try:
        response = urlopen(url)
        linkResult = {
            "link": url,
            "status": response.status,
            "headers": response.headers,
            "message": "link works just fine"
        }
        result["data"].append(linkResult)

    except HTTPError as httpError:
        linkResult = {
            "link": url,
            "status": httpError.code,
            "headers": httpError.headers,
            "message": "The link failed to load with error message '{}'".format(httpError.reason)
        }
        result["data"].append(linkResult)
        
    except Exception as e:
        linkResult = {
            "link": url,
            "status": "err",
            "headers": "err",
            "message": "The link failed to load with error message '{}'".format(e.reason)
        }
        result["data"].append(linkResult)

# Find links in resource
def findLinks(resource):
    # find links
    rawLinks = expression.findall(resource)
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

# detect link in file
def detectLinkInFile(doc):
    # open file
    with open(doc, "r") as text:
        contents = text.read()

    return findLinks(contents)

# detect link in url resource
def detectLinkInUrl(url):
    try:
        htmlString = urlopen(url)
        resource = htmlString.read().decode("utf-8")
        return findLinks(resource)
    
    except HTTPError as http:
        return {
            "result": "oh an HTTP error occured while loading resource",
            "message": "".format(http)
        }
    except Exception as e:
        return {
            "result": "oh an HTTP error occured while loading resource",
            "message": "".format(e)
        }