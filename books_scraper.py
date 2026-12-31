import requests
from bs4 import BeautifulSoup
import csv
import time
with open ("books_data22.csv", "w", newline="", encoding="utf-8-sig") as file:
   writer = csv.writer(file)
   writer.writerow(["Title", "Category",  "UPC", "Stock", "Price", "Rating", "Description", "Link"])

   headers = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_10_1) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/39.0.2171.95 Safari/537.36'}
   url = "https://books.toscrape.com/catalogue/page-1.html"
   
   while url:
        try:
            r = requests.get(url, headers=headers, timeout=20)
            r.encoding = "utf-8"
            soup = BeautifulSoup(r.text, "html.parser")
            books = soup.select("article.product_pod")
        except Exception as e:
          print("page error, retry:", e)
          time.sleep(3)
          continue

        for book in books:
        
            link = book.select_one("h3 a")["href"]
            l = "https://books.toscrape.com/catalogue/"+ link
            for attempt in range(3):
                try:
                    book_r = requests.get(l, headers=headers, timeout=20)
                    book_r.encoding = "utf-8"
                    book_soup = BeautifulSoup(book_r.text, "html.parser")
                    category = book_soup.select("ul.breadcrumb li a")[2].get_text(strip=True)
                    title = book_soup.select_one("div.col-sm-6.product_main h1").get_text(strip=True)
            
                    upc = book_soup.select("table.table.table-striped td")[0].get_text(strip=True)
                    stock = int(book_soup.select_one("p.instock.availability").get_text(strip=True).replace("In stock (", "").replace("available)", "").strip())
                    price = book_soup.select_one("p.price_color").get_text()
                    rating = book_soup.select_one("p.star-rating")["class"][1]

            
                    desc_tag = book_soup.select_one("div#product_description")
                    if desc_tag != None:
                        description = desc_tag.find_next_sibling("p").get_text(strip=True)
                    else:
                        description = "No Description"

                    writer.writerow([title, category, upc, stock, price, rating, description, l])
                    print(l)
                    print(title)
                    print(category)
                    print(stock)
                    print(upc)
                    print(description)
                    print(price)   
                    print(rating) 
                    print("-" * 50)  #YE BSSS AISE 30 DASH DETA H
                    time.sleep(0.5)
                    break
                except Exception as e:
                   print(f"Attempt {attempt + 1} failed:",e)
                   time.sleep(2)
            
                

        u = soup.select_one("li.next")
        if u != None:
            ul = soup.select_one("li.next a")["href"]
            url = "https://books.toscrape.com/catalogue/"+ul
                                
        else:
            url = None

            


             
