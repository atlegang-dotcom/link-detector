import sys
from helper import *


# Filter request
print("Hello there, link detector here, happy to assist")
print("do you want to check a local file resource or an external url resource?")

resource = input("choose 1 between file or url > ")

if resource.lower() == "file":
    file = input("Insert file path > ")
    print (detectLinkInFile(file))

elif resource.lower() == "url":
    url = input("Insert url > ")
    print (detectLinkInUrl(url))

else:
    print("Ooops! you must've added space or gave the wrong option, we don't mind capital letters only")
    resource = input("choose between file or url > ")