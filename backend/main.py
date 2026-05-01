from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

# ---------- CORS ----------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow frontend to connect
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------- Request Model ----------
class Speech(BaseModel):
    text: str

# ---------- AI Analysis ----------
@app.post("/analyze")
def analyze(data: Speech):
    speech = data.text

    # count filler words
    fillers = ["um","uh","like","basically"]
    filler_count = sum(speech.lower().count(word) for word in fillers)

    # calculate score
    score = 10 - filler_count
    if score < 5:
        message = "Try speaking more confidently and reduce filler words."
    elif score < 8:
        message = "Good attempt. Improve structure and clarity."
    else:
        message = "Excellent communication."

    return {"score": score, "feedback": message}