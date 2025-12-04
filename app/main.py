from fastapi import FastAPI
from app.db.models import Base
from app.core.config import engine
from app.api.routers import operators, sources, contacts, leads, stats
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Mini CRM")

app.include_router(operators.router, prefix="/operators", tags=["operators"])
app.include_router(sources.router, prefix="/sources", tags=["sources"])
app.include_router(contacts.router, prefix="/contacts", tags=["contacts"])
app.include_router(leads.router, prefix="/leads", tags=["leads"])
app.include_router(stats.router, prefix="/stats", tags=["stats"])
