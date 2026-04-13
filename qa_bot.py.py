import os
from openai import OpenAI
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
from pydantic import BaseModel

load_dotenv()
client= OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
app=FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*']
)

class Query(BaseModel):
    message: str

@app.post("/ask")
async def ask(query: Query):
    print("Recieved", query.message)
    response= client.chat.completions.create(
        model="gpt-5.3-codex",
        messages=[
            {"role": "system", "content": "You are a QA automation expert. Reply in QA blocks as much as possible"},
            {"role": "user", "content": query.message}
        ]
    )
    return{"response":response.choices[0].message.content}

app.mount("/", StaticFiles(directory="static", html=True), name='static')
