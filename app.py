import requests,random
from bs4 import BeautifulSoup
from flask import Flask,render_template,redirect,request

app = Flask(__name__)

#Method To Get the Quote
def get_Quote():
  randomPage = random.randint(1,10)
  Url = f"https://quotes.toscrape.com/page/{randomPage}"
  source = requests.get(Url,timeout=2).text
  print(Url)
  soup = BeautifulSoup(source,'lxml')

  #A list Contain Boxes Of  Qutoes
  QuoteBox = soup.find_all("div" , class_='quote')
  
  # Get A Radnom Quote From The list
  Box = random.choice(QuoteBox)
  if Box:
    # Get the Quote
    Quote = Box.find('span',class_='text').text
    # Get The list Of tags for the Quote
    Types = Box.div.find_all("a",class_='tag')
  return Quote,Types
  

@app.route("/")
def Index():
  title = "Quote Website"
  Quote , Types = get_Quote()
  return render_template("index.html",
                          title = title,
                          Quote=Quote,
                          Types=Types)

if __name__ == "__main__":
  app.run(debug=True,host="0.0.0.0",port=9090)















