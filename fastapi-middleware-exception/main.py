from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse

app = FastAPI()


# Define a simple route to test the API
@app.get("/hello")
def hello_db_ops():
    return {"message": "Hello, Welcome to FastAPI!"}

# middleware to log http requests, url and route 404 with custom message for not found routes
@app.middleware("http")
async def log_request(request: Request, call_next):
    try:
        print("before request processing....") #print message before initializing request processing
        print(f"Request received: {request.method} {request.url}") #log http method and url
        response = await call_next(request)
        #custom response for 404 not found routes
        if response.status_code == 404:
            return JSONResponse(status_code=404, content={"message": "The requested resource was not found"})   
        print(f"Response sent : {response.status_code}")
        print("after request processing....") #print message after request processing is done
        return response
    except Exception as e:
        return HTTPException(status_code=500, detail="{ ""message"": ""An internal server error occurred""} ")