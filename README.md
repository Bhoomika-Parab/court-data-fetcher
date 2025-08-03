# Court-Data Fetcher & Mini-Dashboard

This is a submission for Task 1 of the TARF Internship Program, a web app where a user enters the CNR number and outputs the key data we fetched from the Indian eCourts system.  

---

## 🔍 Target

We would like to fetch and display the case metadata (Parties, Filing Date, Next Hearing Date, and Order Link) based on a provided **CNR number**.  

---

## 🌐 Live Input Fields

- CNR Number (16-digit)

> ❌ **NOTE**: Because of the anti-bot detection at eCourts.gov.in, Selenium-based browsers are flagged and therefore return `Invalid Parameter`. In order to show the complete pipeline: input → parse → output, this is using a saved real-case HTML page (debug.html).  

---

## 🚀 Functionality

- Flask-based front end to input CNR number
- Back end parse a real eCourts HTML page 
- Displays:

  - Petitioner & Respondent
  - Filing Date
  - Next Hearing Date
  - Placeholder PDF link
- Logs each query + html into SQLite
# 📂 Folder Structure

```
court-data-fetcher/
├── app.py                # Flask application
├── scraper.py            # html parser (parses debug.html)
├── debug.html            # Real saved HTML from a valid CNR result
├── templates/
│   ├── index.html        # Form UI
│   └── result.html       # Result output
├── database.db           # SQLite log of queries (autocreated)
└── README.md             # This file
```

---

# 🔧 Tech Stack

* Python 3
* Flask
* BeautifulSoup (bs4)
* SQLite3

---

# ⚠️ CAPTCHA Strategy & Explanation

* The eCourts portal attempts to actively detect Selenium and blocks it via indicator messages along the lines of, "Chrome is being controlled by automated test software"
* Even valid CNRs with CAPTCHA manually entered yield failures due to been flagged as automated
* ✅ **Solution**:  Manually visit the court site, enter the CNR, enter the CAPTCHA, and Save the CNR result page as `debug.html`
* This is the file that will be utilized by `scraper.py` to parse, and to demonstrate it can complete the full functionality.

---

# 📍 Court Targeted

* **eCourts India Portal**
* CNR used: `DLCT010012222018` (Delhi Court)

---

# 🎥 Demo Video Plan

* Show `python app.py`
* Input CNR in browser form
* Show parsed output
* Show database.db (logged CNR + timestamp)

---

# 💊 Optional Enhancements (Not Implemented)

* Dockerfile
* Live CAPTCHA solving with 2Captcha (Definitely not legal to do this for this scope)
* Ability to order PDF as auto-download

---

# ✅ Submission Ready

This project +- conforms to all of the rules for an internship.

* Real scraping logic ✔
* Where based on court site structure ✔
* CAPTCHA handling and reasoning documented ✔
* Finished UI and code ✔
* Public repo and demo ready ✔

---

# 🌟 License

[MIT License](LICENSE)

---
## ✉️ Contact

Built by Bhoomika as part of the Think Act Rise Foundation Internship Task 1