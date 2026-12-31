from fastapi import FastAPI

from app.routers import health

app = FastAPI(title="HelpDesk")
app.include_router(health.router)


@app.get("/")
def root() -> dict[str, str]:
    return {"service": "helpdesk", "docs": "/docs"}
