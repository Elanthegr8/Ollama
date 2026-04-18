from langchain_ollama import ChatOllama
from langchain_community.utilities import SQLDatabase
from langchain.chains import create_sql_query_chain
import pyodbc

DATABASE_NAME = "my_db_name"   

db_uri = "mssql+pyodbc://localhost/DATABASE_NAME?driver=ODBC+Driver+17+for+SQL+Server?trusted_connection=yes"
db_uri = (
    "mssql+pyodbc://localhost,1433/YourDatabase"
    "?driver=ODBC+Driver+18+for+SQL+Server"
    "&trusted_connection=yes"
    "&TrustServerCertificate=yes")

db = SQLDatabase.from_uri(db_uri)

llm = ChatOllama(model="llama3.2", temperature=0)

chain = create_sql_query_chain(llm, db)

print("Connected successfully!")

question = "How many rows are there in the Customers table?"   

response = chain.invoke({"question": question})

print("Question:", question)
print("\nGenerated SQL:")
print(response)