from urllib.request import *
from urllib.error import *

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