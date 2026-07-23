from fastapi import FastAPI
app=FastAPI()

@app.get("/")
def home():
   return {
             "message":"welcome to student management system"
          }
@app.get("/students")
def students():
   return{
      "page":"students"
   }
@app.get("/about")
def about():
   return{
      "name":"student"
   }