from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
import scraper  # using mock fallback

app = FastAPI()
templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request, "result": None})

@app.post("/fetch", response_class=HTMLResponse)
async def fetch_case(request: Request, case_type: str = Form(...), case_number: str = Form(...), filing_year: str = Form(...)):
    result = scraper.scrape_case_details(case_type, case_number, filing_year)
    return templates.TemplateResponse("index.html", {"request": request, "result": result})
