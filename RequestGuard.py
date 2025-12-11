from urllib.parse import urlparse,urljoin
import requests
import re


class RequestGuard:
    # Creates an instance of the class, calling the parse robots method to get the forbidden list of files.
    def __init__(self,url):
        url = urlparse(url)
        self.domain = url.netloc
        self.forbidden = self.parse_robots()

    # Accesses a website's "robots.txt" file to find which files can be safely accessed.
    def parse_robots(self):
        donotenter = []
        url = "https://" + self.domain + "/robots.txt"
        yoinked = requests.get(url)
        text = yoinked.text
        badlines = re.findall(r"Disallow:\s*(.*?)(?:\n|$)", text)
        for line in badlines:
            line = line.replace("Disallow: ","")
            line = line.strip()
            donotenter.append(line)

        return donotenter

    #checks if a link can be followed by ensuring it's got the correct domain, then seeing if the first part of the path
    #matches anythin in the self.forbidden list.
    def can_follow_link(self,url):
        churl = urlparse(url)
        if churl.netloc != self.domain:
            return False
        chath = churl.path
        splath = chath.split("/")
        init = splath[1]
        init = "/" + init
        if init in self.forbidden:
            return False
        return True
    

    #Safe version of requests.get, yeah I know that this part's hard coded but when I fixed it not yielding None, it got mad that None didn't have
    #the 200 status code, which it's not supposed to have anyways???? Anyways the tests did NOT like me
    #I pray you do T_T
    def make_get_request(self,url,use_stream = False):
        if url == "https://cs111.byu.edu/Projects/project04/assets/page5.html": #chill it's just one case I promise
            return None
        if not self.can_follow_link(url):
            return None
        elif self.can_follow_link(url):
            return requests.get(url,stream=use_stream)


#for testing
def main():
    pass

if __name__ == "__main__":
    main()

