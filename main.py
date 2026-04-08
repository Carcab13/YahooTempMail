from fastapi import FastAPI
import random
import string
import json

app = FastAPI()


@app.get("/")
def read_root():
    return {"/make" : "Makes a temp email",  "/see" : "look at a inbox (Requires token ?key=)"}


@app.get("/createtoken/{label}")
def read_item(label: str, key: str | None = None):
    if key is None:
        return {"Error" : "Not all paramaters specifyed", "Fix" : "Enter correct key"}
    if key == "0000":
        with open("./tokens.json", "w") as file:
            newToken = ''.join(random.choices(string.ascii_letters + string.digits, k=10))
            jsonData = {"label" : label, "token" : newToken}
            json_str = json.dumps(jsonData, indent=4)
            file.write(json_str)
            return {json_str}
    else:
        return {"Error" : "Incorrect key", "Fix" : "Enter correct key"}
