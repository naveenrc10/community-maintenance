import psycopg2

conn = psycopg2.connect(
    host="localhost",
    port="5432",
    database="communityapp",
    user="naveen",
    password="Naveen00000123"
)

print("Connected Successfully")

conn.close()