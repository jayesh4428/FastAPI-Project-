from fastapi import FastAPI
from database import engine, Base
from routes.users import router as users_router
from routes.clients import router as clients_router
from routes.projects import router as projects_router

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/")
def read_root():
    return {
        "message": "Welcome to FastAPI",
        "status": "Running",
        "endpoints": {
            "users": "/docs",
            "clients": "/clients/",
            "projects": "/projects/",
            "api_docs": "/docs",
            "redoc": "/redoc"
        }
    }

app.include_router(users_router)
app.include_router(clients_router)
app.include_router(projects_router)