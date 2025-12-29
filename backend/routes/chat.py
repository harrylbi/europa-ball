from fastapi import APIRouter
from services.retriever import retrieve
from services.llm_client import ask_llm
from services.football_api import get_team_summary

router = APIRouter()

@router.post("/chat")
async def chat(payload: dict):
    question = payload["question"]
    team_id = payload.get("team_id")
    club = get_team_summary(team_id) if team_id else {}
    retrieved = retrieve(question, top_k=5)
    prompt = build_prompt(retrieved, club, question)
    answer = ask_llm(prompt)
    return {"answer": answer, "sources": retrieved["metadatas"]}
