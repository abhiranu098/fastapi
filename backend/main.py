from fastapi import FastAPI, UploadFile
import shutil
from agent_graph import agent_app
import os

UPLOAD_FOLDER = "documents"

@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):

    os.makedirs(UPLOAD_FOLDER, exist_ok=True)

    file_location = os.path.join(UPLOAD_FOLDER, file.filename)

    with open(file_location, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    return {"message": "Upload successful"}

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class ChatRequest(BaseModel):

    question: str


@app.post("/chat")

async def chat(req: ChatRequest):

    result = agent_app.invoke({
        "query": req.question
    })

    return {
        "answer": result["answer"]
    }


from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)