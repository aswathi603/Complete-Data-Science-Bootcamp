'''
Real-World Example-Multithreading for I/O-bound Task
Scenario: Web Scraping
Web Scraping ofte involves making numerous network request to
fetch web pages.These task are I/O-bound because they spenf a lot of 
time waiting for the responses from the servers .
MultiThreading can significantly improve the by allowing 
multiple web pages to be fetched concurrently.
'''

'''
https://python.langchain.com/v0.2/docs/introduction/

https://python.langchain.com/v0.2/docs/concepts/

https://python.langchain.com/v0.2/docs/tutorials/

'''

import threading
import requests
from bs4 import BeautifulSoup

urls=[
    'https://python.langchain.com/v0.2/docs/introduction/',
    'https://python.langchain.com/v0.2/docs/concepts/',
    'https://python.langchain.com/v0.2/docs/tutorials/'
]

def fetch_content(url):
    response=requests.get(url)
    soup=BeautifulSoup(response.content,'html.parser')
    print(f'Fetched {len(soup.text)} characters from {url}')

threads=[]

for url in urls:
    thread=threading.Thread(target=fetch_content,args=(url,))
    threads.append(thread)
    thread.start()

for thread in threads:
    thread.join()

print("All the web pages are fetched.")










