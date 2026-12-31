import time
import requests
from bs4 import BeautifulSoup
import pandas as pd

tuotteet = []
# Kirjoita tähän yhteen: https://books + piste + toscrape + piste + com/catalogue
perus_osoite = "https://books.toscrape.com/catalogue"

for sivu in range(1, 4):
    url = f"{perus_osoite}/page-{sivu}.html"
    print(f"Haetaan tietoja sivulta {sivu}...")
    
    vastaus = requests.get(url)
    vastaus.encoding = "utf-8"
    
    if vastaus.status_code != 200:
        print(f"Virhe sivulla {sivu}: koodi {vastaus.status_code}")
        break

    soup = BeautifulSoup(vastaus.text, "html.parser")
    kortit = soup.find_all("article", class_="product_pod")
    
    for kortti in kortit:
        nimi = kortti.h3.a["title"]
        hinta_teksti = kortti.find("p", class_="price_color").text
        hinta = float(hinta_teksti.replace("£", ""))
        saatavuus = kortti.find("p", class_="instock availability").text.strip()
        suhteellinen_linkki = kortti.h3.a["href"]
        linkki = f"{perus_osoite}/{suhteellinen_linkki}"
        
        tuotteet.append({
            "Tuotteen nimi": nimi,
            "Hinta (£)": hinta,
            "Saatavuus": saatavuus,
            "Linkki": linkki
        })
    
    time.sleep(1)

df = pd.DataFrame(tuotteet)
df.to_excel("verkkokaupan_tuotteet.xlsx", index=False)

print(f"\nValmis! Kerättiin {len(tuotteet)} tuotetta tiedostoon 'verkkokaupan_tuotteet.xlsx'.")