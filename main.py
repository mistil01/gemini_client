from contextlib import asynccontextmanager
from pydantic import BaseModel
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware

from db import Base, engine, get_user_requests, add_request_data
from gemini_client import get_answer_from_api


class PromptRequest(BaseModel):
    prompt: str


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(engine)
    print("all tables are created")
    yield

app = FastAPI(
    title= "My startup",
    lifespan=lifespan
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5500", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/requests")
def my_request(request: Request):
    user_ip_address = request.client.host
    print(f"user_ip_address: {user_ip_address}")
    user_requests = get_user_requests(ip_address=user_ip_address)
    return user_requests


@app.post("/requests")
def send_prompt(
        request: Request,
        data: PromptRequest,
):
    user_ip_address = request.client.host
    prompt = data.prompt
    answer = get_answer_from_api(prompt)
    add_request_data(
        ip_address=user_ip_address,
        prompt=prompt,
        response=answer,
    )
    return {"answer": answer}



