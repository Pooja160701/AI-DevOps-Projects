from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
)

from sqlalchemy.orm import declarative_base

Base = declarative_base()


class Investigation(Base):

    __tablename__ = "investigations"

    id = Column(Integer, primary_key=True, index=True)

    pod_name = Column(String)

    root_cause = Column(Text)

    confidence = Column(Integer)

    recommendation = Column(Text)

    prevention = Column(Text)