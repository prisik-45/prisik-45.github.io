from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Allow frontend hosted on GitHub Pages to call this API
origins = [
    "https://prisik-45.github.io",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "Backend is alive!"}

# Example API endpoint (you can add your logic here)
@app.get("/api/hello")
def hello():
    return {"greeting": "Hey Prince, your FastAPI is deployed!"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app:app", host="0.0.0.0", port=8000, reload=True)
