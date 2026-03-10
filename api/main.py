from fastapi import FastAPI
from pydantic import BaseModel

from agent.agent_controller import ResearchAgent

app = FastAPI()

agent = ResearchAgent()


class ResearchRequest(BaseModel):
    topic: str


@app.get("/")
def root():
    return {"message": "AI Research Agent API is running"}


@app.post("/research")
def research(request: ResearchRequest):

    report = agent.run(request.topic)

    return {
        "topic": request.topic,
        "report": report
    }