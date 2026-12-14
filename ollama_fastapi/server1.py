from fastapi import FastAPI,Body

from ollama import Client

client = Client(
    host="http://localhost:11434"
)


app = FastAPI()

@app.get("/")
def read_root():
    return {"Hello": "World"}

@app.get("/contact-us")
def read_contact_us():
    return {"message": "Contact us at example@email.com"}

@app.post("/chat")
def chat(message: str = Body(..., description="The message to send to the model")):
    response = client.chat(
        model="qwen2.5:1.5b",
        messages=[{"role": "user", "content": message}],
    )
    return {"response": response.message.content}  # response["content"] is same as response.message.content



# To run write fastapi dev server.py