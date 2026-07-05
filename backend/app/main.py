from fastapi import FastAPI

app = FastAPI(title='FastAPI-ML-Banking')

@app.get("/")
def home():
    return {"message": "Welcome to the Nextgen Banking API"}

# if __name__ == '__main__':
#     uvicorn.run(app, host="127.0.0.1", port=8000)