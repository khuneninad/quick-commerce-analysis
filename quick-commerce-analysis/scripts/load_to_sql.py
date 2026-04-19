from sqlalchemy import create_engine,text

def create_database():
    engine = create_engine("mysql+pymysql://root:root@localhost")

    with engine.connect() as conn:
        conn.execute(text("CREATE DATABASE IF NOT EXISTS quick_commerce_analysis"))
        print("Database ensured ✅")

def load_to_sql(df, mode="append"):
    engine = create_engine("mysql+pymysql://root:root@localhost/quick_commerce_analysis")

    df.to_sql(
        name="quick_commerce_orders",
        con=engine,
        if_exists=mode,   # 👈 append data for real-time
        index=False
    )

    print(f"Data loaded with mode = {mode} ✅")
    print("New batch appended to MySQL ✅")