from fastapi import APIRouter, Request
from app.rate_limiter import rate_limit
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")

@router.get("/", response_class=HTMLResponse)
async def home(request: Request):
  return templates.TemplateResponse(request, "index.html", {"request": request})


@router.get("/limited")
async def limited(request: Request):
  await rate_limit(request)
  return {"message": "You are within rate limit"}