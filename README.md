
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
which countries news are you interested in (in/us/uk...)? : us
You want to see headlines related to which field (technology/healthcare/sports..) or leave blank for all? : The top 10 headlines are: 
1. China warns citizens against Japan travel as Taiwan spat escalates - CNN
 Source: CNN
 Link: https://www.cnn.com/2025/11/15/china/china-japan-taiwan-takaichi-intl-hnk

2. Trump cuts ties with Marjorie Taylor Greene, once among his top MAGA-world defenders - NPR 
 Source: NPR
 Link: https://www.npr.org/2025/11/15/g-s1-97954/trump-marjorie-taylor-greene

3. Millie Bobby Brown Claps Back At ‘Stranger Things’ Red Carpet Photographer: “ You Smile!” - Deadline
 Source: Deadline
 Link: http://deadline.com/2025/11/millie-bobby-brown-claps-back-stranger-things-photographer-1236618310/

4. Ukraine’s $200 Billion Lifeline From Europe Stumbles on Pushback in Belgium - The Wall Street Journal
 Source: The Wall Street Journal
 Link: https://www.wsj.com/world/europe/ukraines-200-billion-lifeline-from-europe-stumbles-on-pushback-in-belgium-b38d0453

5. ‘Jimmy Kimmel Live!’ Bandleader Cleto Escobedo III’s Cause of Death Revealed - Rolling Stone
 Source: Rolling Stone
 Link: http://www.rollingstone.com/music/music-news/cleto-escobedo-iii-cause-of-death-revealed-1235465652/

6. US justice department investigates Epstein's alleged ties to Clinton and banks after Trump request - BBC
 Source: BBC News
 Link: https://www.bbc.com/news/articles/cj97x2lere0o

7. College football coach John Beam from ‘Last Chance U’ has died after being shot - KTLA     
 Source: KTLA Los Angeles
 Link: https://ktla.com/news/ap-suspect-arrested-in-shooting-of-last-chance-u-coach-john-beam-oakland-police-say/

8. How California’s ultimate power broker went down - Politico
 Source: Politico
 Link: https://www.politico.com/news/2025/11/14/how-californias-ultimate-power-broker-went-down-00653137

9. First U.S. case of human bird flu in 9 months confirmed in Washington state - The Washington Post
 Source: The Washington Post
 Link: https://www.washingtonpost.com/health/2025/11/14/human-bird-flu-washington-state/      

10. Screen Actors Guild Awards changes name from SAG to The Actor Awards - BBC
 Source: BBC News
 Link: https://www.bbc.com/news/articles/c797032ldp5o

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

