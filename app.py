from flask import Flask, render_template, request
from scraper import fetch_case_data
import sqlite3
import datetime

app = Flask(__name__)

def log_case(cnr_number, raw_html):
    conn = sqlite3.connect("case_logs.db")
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS case_logs
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  cnr_number TEXT,
                  raw_html TEXT,
                  timestamp TEXT)''')
    c.execute("INSERT INTO case_logs (cnr_number, raw_html, timestamp) VALUES (?, ?, ?)",
              (cnr_number, raw_html, datetime.datetime.now().isoformat()))
    conn.commit()
    conn.close()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/result", methods=["POST"])
def result():
    cnr_number = request.form["cnr_number"]
    data, raw_html, error = fetch_case_data(cnr_number)

    if error:
        log_case(cnr_number, raw_html or "")
        return f"<h3>Error: {error}</h3><a href='/'>Go Back</a>"

    log_case(cnr_number, raw_html)
    return f"""
    <h2>Case Details</h2>
    <p>Parties: {data['party_1']} vs {data['party_2']}</p>
    <p>Filing Date: {data['filing_date']}</p>
    <p>Next Hearing: {data['next_hearing_date']}</p>
    <a href="{data['latest_order_pdf']}" target="_blank">Download Latest Order</a>
    """

if __name__ == "__main__":
    app.run(debug=True)
