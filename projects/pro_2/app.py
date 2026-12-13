from flask import Flask

app = Flask(__name__)

@app.get('/') 
def home():
  return "FastApi Home"

@app.get('/contact')
def contact() :
  return "contact us via 9441438294"

@app.get("/final")
def final():
  return "final text of fastapi container"

if __name__ == "__main__" :
  app.run(host="0.0.0.0", port=5000)