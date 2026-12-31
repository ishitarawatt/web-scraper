import requests
from bs4 import BeautifulSoup
import csv
import time

URL = "https://books.toscrape.com/catalogue/page-{}.html"

products = []

for page in range(1, 4):
    response = requests.get(URL.format(page), timeout=10)
    response.raise_for_status()
    response.encoding = "utf-8"  # the site does not say its encoding, and a wrong guess breaks the £ sign
    soup = BeautifulSoup(response.text, "html.parser")

    books = soup.select(".product_pod")

    for book in books:
        title = book.h3.a["title"]
        price = book.select_one(".price_color").text
        rating = book.p["class"][1]

        products.append([title, price, rating])

    time.sleep(2)

with open("products.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["Title", "Price", "Rating"])
    writer.writerows(products)

print("Data saved to products.csv")
