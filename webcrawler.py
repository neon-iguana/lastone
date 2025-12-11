import requests
from bs4 import BeautifulSoup
import matplotlib as plt
import sys
from RequestGuard import RequestGuard
import image_processing
from urllib.parse import urljoin,urlsplit



counter = {}

def linkcounter(url):
    tovisit = []
    counts = {}
    page = RequestGuard.make_get_request(url)
    html = BeautifulSoup(page.text,"html.parser")
    for tag in html.find_all('a'):
        href = tag.get('href')
        split = urlsplit(url)
        split.fragment = None
        link = urljoin(split)
        tovisit.append(link)
        print(link)
    return tovisit




    
    




def plotter():
    pass

def img():
    pass


def main(arg):
    linkcounter(arg)
    """
    if len(arg) < 5:
        print("print invalid arguments")
    try:
        if arg[0] == "-c":
            linkcounter()
        if arg[0] == "-p":
            plotter()
        if arg[0] == "-i":
            img()

    except Exception as e:
        print(f"invalid arguments, your error was {e}")
    """

if __name__ == "__main__":
    main(sys.argv[1])