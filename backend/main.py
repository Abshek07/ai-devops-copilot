from fastapi import FastAPI, UploadFile, File
from rag_pipeline import process_logs, ask_question
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "AI DevOps Copilot Running"}

@app.post("/upload-log/")
async def upload_log(file: UploadFile = File(...)):

    content = await file.read()

    log_text = content.decode("utf-8")

    result = process_logs(log_text)

    return {"message": result}

@app.get("/ask/")
def ask(query: str):

    answer = ask_question(query)

    return {"response": answer}