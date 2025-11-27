
from fastapi import FastAPI
from pydantic import BaseModel
from analyzer.basic import analyze_basic
from analyzer.advanced import analyze_advanced

app = FastAPI(title="Text Sentiment & NLP Insights API")

class Input(BaseModel):
    text: str

@app.post("/v1/basic")
def basic_endpoint(data: Input):
    return analyze_basic(data.text)

@app.post("/v1/advanced")
def advanced_endpoint(data: Input):
    return analyze_advanced(data.text)
