from  fastapi import FastAPI,HTTPException

app = FastAPI()

@app.get("/")
def home():
    return{"name":'welcome to the calculator project'}

@app.get("/add")
def addition(num1:int,num2:int):
    result =num1 + num2
    return{"answer": result}

@app.get("/subtraction")
def subtraction(num1:int,num2:int):
    result =num1 - num2
    return{"answer": result}

@app.get("/multiplication")
def multiplication(num1:int,num2:int):
    result =num1 * num2
    return{"answer" :result}

@app.get("/division")
def division(num1:int,num2:int):
    if num2== 0:
        raise HTTPException(status_code=400, detail="0")
    result =num1 / num2
    return{"answer": result}

@app.get("/modulo")
def modulo(num1: int,num2: int):
    if num2 == 0:
        raise HTTPException(status_code=400,detail="0")
    result = num1 % num2
    return{"answer": result}

@app.get("/power")
def power(num1:int,num2:int):
    result = num1 ** num2
    return{"answer": result}

