import requests
import os
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("HEADLINES_API_KEY")
URL = "https://newsapi.org/v2/top-headlines"

a = input("which counties news are you interested in (in/us/uk...) ? : ").lower()
b = input("You want to see headlines related to which feild (technology/ healthcare /sports..) or leave blank for all? : ").lower()

params = { "country" : a ,
           "category" : b if b else None, 
           "apikey" : API_KEY
}

response = requests.get(URL , params = params)
if response.status_code==200 :
    data = response.json()
    if data["status"]=="ok" and data["totalResults"]>0 :
        c = data["articles"]
        print(f"The top 10 headlines are: ")

        for i, articles in enumerate(c[:10], 1):  # show top 10
            print(f"{i}. {articles['title']}")
            if articles["source"]["name"]:
                print(f" Source: {articles['source']['name']}")
            if articles["url"]:
                print(f" Link: {articles['url']}\n")
    else:
       print("No news articles found. Try another category or country")

else:
    print(f"Error : {response.status_code}")

