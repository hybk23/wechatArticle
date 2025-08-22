from sqlalchemy import create_engine, Column, String, DateTime, Text, UniqueConstraint
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime, timedelta
from config import DATABASE_URL
from sqlalchemy import Integer


Base = declarative_base()
engine = create_engine(DATABASE_URL, echo=False)
Session = sessionmaker(bind=engine)



class Record(Base):
    __tablename__ = 'records'
    id = Column(Integer, primary_key=True, autoincrement=True)
    from_user = Column(String)
    msg_id = Column(String)
    msg_type = Column(String)
    title = Column(String)
    desc = Column(Text)
    url = Column(String)
    timestamp = Column(DateTime, default=datetime.utcnow)

    __table_args__ = (UniqueConstraint('url', 'from_user', name='uix_url_user'),)

class Subscriber(Base):
    __tablename__ = 'subscribers'
    id = Column(Integer, primary_key=True, autoincrement=True)
    email = Column(String, unique=True, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
Base.metadata.create_all(engine)

def save_record(from_user, msg_id, msg_type, title, desc, url):
    session = Session()
    rec = Record(from_user=from_user, msg_id=msg_id,msg_type = msg_type,  title = title,desc = desc, url=url)
    session.merge(rec)
    session.commit()
    session.close()

def get_records_grouped_last_week():
    session = Session()
    week_ago = datetime.utcnow() - timedelta(days=7)
    records = session.query(Record).filter(Record.timestamp >= week_ago).all()
    session.close()

    grouped = {}
    for r in records:
        if r.url not in grouped:
            grouped[r.url] = {
                "url": r.url,
                "users": set(),
                "first_time": r.timestamp,
            }
        grouped[r.url]["users"].add(r.from_user)
        if r.timestamp < grouped[r.url]["first_time"]:
            grouped[r.url]["first_time"] = r.timestamp

    return [
        {
            "url": item["url"],
            "users": list(item["users"]),
            "first_time": item["first_time"]
        }
        for item in grouped.values()
    ]


# 获取邮箱列表
def get_subscribers():
    session = Session()
    rows = session.query(Subscriber.email).all()
    session.close()
    return rows