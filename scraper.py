from bs4 import BeautifulSoup

def fetch_case_data(cnr_number):
    try:
        with open("debug.html", "r", encoding="utf-8") as f:
            html = f.read()

        soup = BeautifulSoup(html, "html.parser")

        petitioner_table = soup.find("table", class_="Petitioner_Advocate_table")
        respondent_table = soup.find("table", class_="Respondent_Advocate_table")

        party_1 = petitioner_table.find("td").get_text(strip=True) if petitioner_table else "Not found"
        party_2 = respondent_table.find("td").get_text(strip=True) if respondent_table else "Not found"

        filing_date = "N/A"
        hearing_date = "N/A"

        details_table = soup.find("table", class_="case_details_table")
        if details_table:
            cells = details_table.find_all("td")
            for i in range(len(cells)):
                label = cells[i].get_text(strip=True)
                if "Filing Date" in label:
                    filing_date = cells[i + 1].get_text(strip=True)
                if "Next Hearing Date" in label:
                    hearing_date = cells[i + 1].get_text(strip=True)

        data = {
            "party_1": party_1,
            "party_2": party_2,
            "filing_date": filing_date,
            "next_hearing_date": hearing_date,
            "latest_order_pdf": "#"
        }

        return data, html, None

    except Exception as e:
        return None, None, str(e)
