
from fastapi import FastAPI
from pydantic import BaseModel
import httpx

app = FastAPI()


class TextRequest(BaseModel):
    text: str


class AnalysisResponse(BaseModel):
    word_count: int
    character_count: int


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.post("/analyze", response_model=AnalysisResponse)
def analyze_text(request: TextRequest):
    words = request.text.split()
    word_count = len(words)
    chars = len(request.text.strip())
    
    return {
        "word_count":word_count ,
        "character_count":chars
    }


@app.get("/joke")
def get_joke():
    try:
        response = httpx.get(
            "https://icanhazdadjoke.com/",
            headers={"Accept": "application/json"},
            timeout=10
        )

        response.raise_for_status()

        data = response.json()

        return {
            "joke": data["joke"]
        }

    except httpx.TimeoutException:
        return {"error": "Request took too long!"}

    except httpx.HTTPStatusError:
        return {"error": "External API returned an HTTP error!"}

    except httpx.RequestError:
        return {"error": "Network error!"}
