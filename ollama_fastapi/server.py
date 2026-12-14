from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"Hello": "World"}

@app.get("/contact-us")
def read_contact_us():
    return {"message": "Contact us at example@email.com"}


# To run write fastapi dev server.py