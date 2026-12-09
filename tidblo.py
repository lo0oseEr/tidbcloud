from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import pymysql

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

conn = pymysql.connect(
    host=os.getenv("TIDB_HOST"),
    port=int(os.getenv("TIDB_PORT")),
    user=os.getenv("TIDB_USER"),
    password=os.getenv("TIDB_PASSWORD"),
    database=os.getenv("TIDB_DATABASE"),
    autocommit=True
)


cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS Employee(
    eid INT PRIMARY KEY,
    name VARCHAR(100),
    age INT,
    salary DECIMAL(10,2),
    design VARCHAR(50)
)
""")

class Employee(BaseModel):
    eid: int
    name: str
    age: int
    salary: float
    design: str


@app.get("/")
def home():
    return {"message": "Employee API Running Successfully"}


@app.get("/employees")
def get_employees():

    cursor.execute("SELECT * FROM Employee")
    rows = cursor.fetchall()

    employees = []

    for row in rows:
        employees.append({
            "eid": row[0],
            "name": row[1],
            "age": row[2],
            "salary": float(row[3]),
            "design": row[4]
        })

    return employees


@app.post("/employee")
def add_employee(emp: Employee):

    cursor.execute(
        """
        INSERT INTO Employee
        VALUES(%s,%s,%s,%s,%s)
        """,
        (emp.eid,
         emp.name,
         emp.age,
         emp.salary,
         emp.design)
    )

    return {"message": "Employee Added"}


@app.put("/employee/{eid}")
def update_employee(eid: int, emp: Employee):

    cursor.execute(
        """
        UPDATE Employee
        SET name=%s,
            age=%s,
            salary=%s,
            design=%s
        WHERE eid=%s
        """,
        (
            emp.name,
            emp.age,
            emp.salary,
            emp.design,
            eid
        )
    )

    return {"message": "Employee Updated"}


@app.delete("/employee/{eid}")
def delete_employee(eid: int):

    cursor.execute(
        "DELETE FROM Employee WHERE eid=%s",
        (eid,)
    )

    return {"message": "Employee Deleted"}