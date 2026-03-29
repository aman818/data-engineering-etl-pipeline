from db.db_config import get_engine
from sqlalchemy import text

def load_data(df):
    engine = get_engine()

    with engine.begin() as conn:
        for _, row in df.iterrows():
            query = text("""
            INSERT INTO users_data (id, name, email, city, company)
            VALUES (:id, :name, :email, :city, :company)
            ON DUPLICATE KEY UPDATE
                name=VALUES(name),
                email=VALUES(email),
                city=VALUES(city),
                company=VALUES(company)
            """)

            conn.execute(query, {
                "id": int(row["id"]),
                "name": row["name"],
                "email": row["email"],
                "city": row["city"],
                "company": row["company"]
            })

    print("✅ Data Loaded with UPSERT")