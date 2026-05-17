from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import init_db
from routes import emails, rules, history, config

app = FastAPI(title="Command Mail Center", description="Gmail categorization agent")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
def startup():
    init_db()

app.include_router(emails.router)
app.include_router(rules.router)
app.include_router(history.router)
app.include_router(config.router)

@app.get("/")
def root():
    return {"message": "Command Mail Center API"}

@app.get("/health")
def health():
    return {"status": "ok"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
