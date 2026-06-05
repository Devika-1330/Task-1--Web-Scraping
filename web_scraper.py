import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://books.toscrape.com/"

response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")

books = []

for item in soup.find_all("article", class_="product_pod"):

    title = item.h3.a["title"]

    price = item.find(
        "p",
        class_="price_color"
    ).text

    rating = item.find("p")["class"][1]

    availability = item.find(
        "p",
        class_="instock availability"
    ).text.strip()

    books.append([
        title,
        price,
        rating,
        availability
    ])

df = pd.DataFrame(
    books,
    columns=[
        "Title",
        "Price",
        "Rating",
        "Availability"
    ]
)

df.to_csv(
    "books_dataset.csv",
    index=False
)

print("Dataset saved successfully!")