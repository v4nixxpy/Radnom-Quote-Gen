# 📜 Random Quote App

A simple Flask web app that scrapes a random quote from [quotes.toscrape.com](https://quotes.toscrape.com) and displays it with a clean dark UI.

---

## 🚀 Features

- Scrapes a random quote from a random page (1–10)
- Displays the quote text and its tags
- Clean dark glassmorphism UI
- Refresh button to get a new quote

---

## 🛠️ Tech Stack

| Tool | Purpose |
|---|---|
| `Python` | Backend language |
| `Flask` | Web framework |
| `BeautifulSoup4` | HTML parsing |
| `requests` | HTTP requests |
| `Jinja2` | HTML templating |

---

## 📦 Installation

**1. Clone the repo**
```bash
git clone https://github.com/your-username/random-quote-app.git
cd random-quote-app
```

**2. Create a virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```

---

## ▶️ Usage

```bash
python app.py
```

Then open your browser at:
```
http://localhost:9090
```

Every time you visit `/` or click **New Quote**, the app fetches a fresh random quote.

---

## 📁 Project Structure

```
random-quote-app/
│
├── app.py               # Flask app + scraping logic
├── requirements.txt     # Packages Needed
├── templates/
│   └── index.html        # Frontend template
└── README.md

```

---

## ⚙️ How It Works

1. A random page number (1–10) is picked
2. `requests` fetches the HTML from `quotes.toscrape.com/page/{n}`
3. `BeautifulSoup` parses the page and picks a random quote `<div>`
4. The quote text and tags are passed to the Jinja2 template
5. Flask renders and returns the HTML to the browser

---

## 🖼️ Preview

> *"The world as we have created it is a process of our thinking."*
> 
> `change` `deep-thoughts` `thinking` `world`

---

## 📄 License

MIT License — feel free to use and modify.
