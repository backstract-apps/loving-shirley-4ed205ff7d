

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-070a8898b97a47dc9555ca8b58f1b2b1-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzcxMTY4ODYsInAiOnsicm9hIjp7Im5zIjpbIjAxOWRjNDZiLTkyMDEtN2I2NS05MWQyLWQxMDcyYjcwMzYzMSJdfSwicnciOnsibnMiOlsiMDE5ZGM0NmItOTIwMS03YjY1LTkxZDItZDEwNzJiNzAzNjMxIl19fSwicmlkIjoiMjhiZmY1ZDctMmNkMy00NTI1LTljMDctZjgxMmI4ZDhhYzY0In0.Aaq9WkwJBG0lAJCA9M5GdhLTFWLB1HnCHqynlkX_Fw7wmd8CZQgPD_uoxB_7ffsZlyhGRDIymB3XTGEAeatJBw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

