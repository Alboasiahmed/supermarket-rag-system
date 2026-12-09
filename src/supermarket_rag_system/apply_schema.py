from supermarket_rag_system.db import connect


if __name__ == "__main__":
    with open("schema.sql", "r", encoding="utf-8") as file:
        sql_query = file.read()

        
    with connect() as conn:
        conn.execute(sql_query)
        print("Schema Applied")