
# 📰 Top Headlines News Fetcher (Python)

![Python](https://img.shields.io/badge/Language-Python-blue)
![API](https://img.shields.io/badge/API-NewsAPI-green)
![Category](https://img.shields.io/badge/Category-CLI%20Tool-orange)
![Status](https://img.shields.io/badge/Status-Active-brightgreen)

A Python CLI application that fetches **top headlines** from any country and optional news category (technology, health, sports, business, etc.) using the **NewsAPI**.

The app uses secure API key handling via a `.env` file and prints the **top 10 headlines** with their sources and links.

---

## 🚀 Features

- 🌍 Fetch news from **any country** using country codes (in, us, uk, au...)  
- 📰 Select **specific categories** (technology, health, sports, business, science…)  
- 🔒 API key stored safely in `.env`  
- 📑 Shows **top 10 latest headlines**  
- 🔗 Displays article source + clickable link  
- ✔ Beginner-friendly CLI tool  

---

## 📁 Project Structure

```
News_Headlines_App/
│
├── NewsHeadlinesApp.py
├── .env                # contains your API key
├── .gitignore          # prevents sensitive data from being pushed
└── README.md
```

---

## 🔑 Environment Variables

Create a `.env` file in your project folder and add:

```
HEADLINES_API_KEY=api_key_here
```

⚠️ **Never upload your API key to GitHub.**  
 `.env` must be added to `.gitignore`.

---

## 📦 Installation & Setup

### 1️⃣ Install dependencies

```bash
pip install requests python-dotenv
```

### 2️⃣ Add your API key  
Create `.env`:

```
HEADLINES_API_KEY=api_key_here
```

### 3️⃣ Run the script

```bash
python NewsHeadlinesApp.py
```

---

## 📝 Example Output

```
which countries news are you interested in (in/us/uk...)? : in
You want to see headlines related to which field (technology/healthcare/sports..) or leave blank for all? : technology

The top 10 headlines are:
1. Apple launches new AI-powered features for developers
   Source: TechCrunch
   Link: https://techcrunch.com/example-article
```

---

## 💡 Concepts Used

- API requests (`requests`)
- Environment variables with `python-dotenv`
- JSON parsing
- User input handling
- Filtering categories & country codes
- Secure credential management

---

## 🌟 Future Improvements

- Add pagination (see next 10, next 20 headlines)
- Save results to a text or CSV file
- Add colored output with `colorama`
- Add GUI version using Tkinter or Streamlit

---

## 🛡 License  
MIT License

---

## 👤 Author  
**riyagoyal08010-glitch**

