from fastapi import FastAPI

app = FastAPI()

@app.get('/')
def greet():
    return{
        'message':'Welcome to FastAPI'
    }

@app.get('/health')
def health():
    return{
        'message':'Your API is healthy'
    }