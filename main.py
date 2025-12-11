import os

from dotenv import load_dotenv

if __name__ == "__main__":
    load_dotenv()
    
    db_host = os.getenv("DATABASE_HOST")
    db_port = os.getenv("DATABASE_PORT")
    db_user = os.getenv("DATABASE_USER")
    db_password = os.getenv("DATABASE_PASSWORD")

    print(f"Connecting to database at {db_host}:{db_port} with user {db_user}")
    print("Welcome to the World of Python!!!")
