import psycopg2
import os

def get_connection():
    conn = psycopg2.connect(os.getenv("DATABASE_URL"))
    
    cur = conn.cursor()
    cur.execute("SELECT current_database();")
    print("Connected DB:", cur.fetchone())
    
    return conn