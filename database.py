

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-bc7687222177438e9dda33a926bc0918-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NjY2NzI4MTMsInAiOnsicm9hIjp7Im5zIjpbImIxNzY5MTk2LTI5NjEtNGZjYy1iOWU4LTk2YjNhZTY3MTJhNyJdfSwicnciOnsibnMiOlsiYjE3NjkxOTYtMjk2MS00ZmNjLWI5ZTgtOTZiM2FlNjcxMmE3Il19fSwicmlkIjoiZmQ4ZjEwZmQtNzAxNC00Yzk0LTg3ZWMtYTQ3MTI1ZTA5NTVmIn0.dTcscQSMJ4L3ZZq5tDySg4IIieEeufNdcsAKbRu82ooJLKTs5LVQt_Oq01Khh9xfwb3Iovctku2cdncg3Rb7Bg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

