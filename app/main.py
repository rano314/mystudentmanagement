from fastapi import FastAPI
from .schemas import Student
app=FastAPI()
students_db=[]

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
@app.get("/rank")
def rank():
   return {
      "name":"student",
      "rank":"int"
   }
@app.post("/students")
def create_student(student:Student):
   students_db.append(student)
   return{
      "massege":"Student data saved successfully",

         }
@app.get("/studentsdata")
def get_student():
   return students_db