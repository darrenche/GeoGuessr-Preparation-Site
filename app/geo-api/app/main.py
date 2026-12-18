import json
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

BASE_DIR = Path(__file__).parent
DATA_FILE = BASE_DIR / "data" / "metas.json"
STATIC_DIR = BASE_DIR / "static"


class Meta(BaseModel):
    id: int
    country: str
    title: str
    description: str
    category: str


def load_metas() -> list[Meta]:
    with DATA_FILE.open(encoding="utf-8") as f:
        return [Meta(**item) for item in json.load(f)]


app = FastAPI(title="GeoGuessr Prep API")
METAS = load_metas()


@app.get("/healthz")
def healthz() -> dict:
    return {"status": "ok"}


@app.get("/metas", response_model=list[Meta])
def list_metas(country: str | None = None) -> list[Meta]:
    if country is None:
        return METAS
    return [m for m in METAS if m.country.lower() == country.lower()]


@app.get("/metas/{meta_id}", response_model=Meta)
def get_meta(meta_id: int) -> Meta:
    for meta in METAS:
        if meta.id == meta_id:
            return meta
    raise HTTPException(status_code=404, detail="Meta not found")


@app.get("/", include_in_schema=False)
def index() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")
