# Court Data Fetcher (Internship Task - TARF)

This project is made for the Think Act Rise Foundation internship task. The goal was to build a simple web app where users can enter a CNR number and get the case details from the Indian court system.

Due to CAPTCHA and automation restrictions on the official court site, I couldn't directly scrape live data. So I manually saved the HTML of one real case page and built the backend to parse that file and show results like:
- Petitioner and Respondent
- Filing Date
- Next Hearing Date
- (Placeholder for PDF link)

---

## Tech Used
- Python
- Flask
- BeautifulSoup
- SQLite

---

## How it works:
1. User enters a CNR number.
2. The backend fetches details from a saved HTML (`debug.html`).
3. Case details are shown on the webpage.
4. Each query is saved in an SQLite database.

---

## Limitations
- Live scraping from the court site is blocked due to CAPTCHA.
- PDF link is just a placeholder because the original page didn’t include a downloadable order.

---

## Notes
- This project focuses on backend logic and basic UI.
- If CAPTCHA restrictions weren’t there, I could've made this work on live data.
