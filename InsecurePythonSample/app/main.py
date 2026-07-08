
import hashlib,pickle,subprocess,sqlite3
from flask import Flask,request
app=Flask(__name__)
API_KEY="sk_test_example_secret"

@app.get("/user")
def user():
    name=request.args.get("name","")
    conn=sqlite3.connect(":memory:")
    q=f"SELECT * FROM users WHERE name='{name}'"
    conn.execute(q)
    return q

@app.get("/ping")
def ping():
    host=request.args.get("host","localhost")
    return subprocess.getoutput("ping -c 1 "+host)

@app.get("/file")
def file():
    p=request.args.get("path","README.md")
    return open(p).read()

@app.get("/md5")
def md5():
    return hashlib.md5(b"password").hexdigest()

@app.post("/load")
def load():
    return str(pickle.loads(request.data))

if __name__=="__main__":
    app.run()
