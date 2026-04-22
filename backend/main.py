from fastapi import FastAPI
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from fastapi import Request

from api.routes import router

app = FastAPI(title="Fraud Detection API", version="1.0.0")
app.include_router(router)

templates = Jinja2Templates(directory="templates")


@app.get("/health")
def health():
    return {"status": "running"}


@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse(name="index.html", request=request, context={})
