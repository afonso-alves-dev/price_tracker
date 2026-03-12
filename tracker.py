import requests
from bs4 import BeautifulSoup
import pandas as pd
from datetime import datetime

URL = "https://example.com"

def get_price():
    r = requests.get(URL)
    soup = BeautifulSoup(r.text,"html.parser")
    price = 100  # exemplo
    return price

def save_price(price):
    try:
        df = pd.read_csv("prices.csv")
    except:
        df = pd.DataFrame(columns=["date","price"])

    new = {"date":datetime.now(),"price":price}
    df = df.append(new,ignore_index=True)
    df.to_csv("prices.csv",index=False)

def main():
    price = get_price()
    print("Preço:",price)
    save_price(price)

if __name__ == "__main__":
    main()