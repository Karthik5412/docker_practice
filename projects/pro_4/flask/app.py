from flask import Flask
import pymysql 

app = Flask(__name__)

def establish_connection() :
  connection = pymysql.connect(
  host ="sql_con",
  user = "root",
  passwd= "root",
  database="db_docker"
  )
  
  return connection

@app.route("/")
def home() :
  return "This is a network"

@app.route("/data_insert")
def data_insert() :
  connection = establish_connection()
  
  cursor = connection.cursor()
  
  query = "INSERT INTO temp (CITY,TEMP) VALUES (%s,%s)"
  
  data = [("New York", 25), ("Delhi",35), ("London", 30)]
  
  for i in data :
    cursor.execute(query, i)

  connection.commit()
  cursor.close()
  connection.close() 
  
  return "Data added successfully"


if __name__ == "__main__" :
  app.run(host="0.0.0.0",port=5000, debug=True)