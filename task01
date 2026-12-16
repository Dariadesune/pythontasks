from fastapi import FastAPI
import uvicorn

app = FastAPI()


@app.get("/")
async def hello_world():
    return {"message": "Hello world!"}


if __name__ == "__main__":
    uvicorn.run("main:app", reload=True)
