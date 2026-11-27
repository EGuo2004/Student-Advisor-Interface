from os import getenv
import psycopg2 as psql

def get_db_connection():
  return psql.connect(
    dbname=getenv("DATABASE_NAME"),
    user=getenv("DATABASE_USER"),
    password=getenv("DATABASE_PASSWORD"),
    host=getenv("DATABASE_HOST"),
    port=int(getenv("DATABASE_PORT", 5432)),
  )