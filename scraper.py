import requests
from bs4 import BeautifulSoup
import time
import csv

url = 'https://books.toscrape.com'
bookname = []
bookprice = []
raiting = []
page = 0
page = requests.get(url)
soup = BeautifulSoup(page.content, 'lxml')
booksname = soup.find_all('h3')
booksprice = soup.find_all('p' , class_ = 'price_color')
raitn = soup.find_all('p' , class_ = 'star-rating')
pages = soup.find('li', class_='current').text.strip()
pagestot = int(pages.split()[-1])

for i in range(1, pagestot + 1):
    if i == 1:
          pageurl = 'https://books.toscrape.com/'
    else:
        pageurl = f'https://books.toscrape.com/catalogue/page-{i}.html'
    page = requests.get(pageurl)
    soup = BeautifulSoup(page.content, 'lxml')
    booksname = soup.find_all('h3')
    booksprice = soup.find_all('p', class_='price_color')
    raitn = soup.find_all('p', class_='star-rating')

    for s in range (len(booksname)):
        bookname.append(booksname[s].a.text)
        bookprice.append(booksprice[s].text)
        raiting.append(raitn[s]['class'][1])

    time.sleep(1)

    print(f'done {i} pages')

with open("books.csv", 'w') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(['bookname','bookprice','raiting'])
    for i in range(len(bookname)):
        writer.writerow([bookname[i], bookprice[i], raiting[i]])
