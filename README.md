## 📸 Demo Screenshots

### 🔍 Project Infographic
![Infographic]( Infographic.png)

### ✅ Output Example
![Case Output](demo.png)



# 🏛️ Court Case Fetcher & Mini-Dashboard

A lightweight web app built using FastAPI that allows users to search for Indian court cases by providing case type, number, and filing year. It fetches and displays case metadata such as party names, filing date, next hearing date, and links to judgment/order PDFs.

---

## ✅ Features

- 🎯 Simple UI form to input court case details
- ⚙️ Backend powered by FastAPI
- 📄 Mock scraper returns valid sample case data
- 📥 Supports download links to order/judgment PDFs
- ❌ Graceful error handling if scraping fails

---

## 🛠️ Tech Stack

- **Backend**: FastAPI
- **Frontend**: Jinja2 templates
- **Scraping**: Selenium (disabled fallback)
- **Database**: Not used (can be extended with SQLite/PostgreSQL)
- **Server**: Uvicorn

---

## ⚠️ CAPTCHA Notice

Automated scraping on Indian eCourts site is **blocked by CAPTCHA**, which cannot be bypassed legally or reliably.

### Strategy:
- Attempted automated scraping with Selenium (see `scraper_real.py`)
- Due to CAPTCHA, this version uses mocked data via `scraper.py`
- Mocked responses demonstrate full UI/UX and logic

---

## 🚀 How to Run Locally

### 1. Clone and Setup

```bash
git clone https://github.com/yourusername/court-case-fetcher.git
cd court-case-fetcher
python -m venv .venv
.\.venv\Scripts\Activate  # on Windows
pip install -r requirements.txt





