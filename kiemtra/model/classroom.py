from sqlalchemy import Column , Integer , String 
from sqlalchemy.orm import relationship
from database.base import Base

class ClassRoom(Base):
    __tablename__ = "classrooms"
    id = Column(Integer ,primary_key=True , autoincrement=True)
    class_code = Column(String(20),nullable=False , unique= True)
    class_name = Column(String(100), nullable=False)
    student = relationship("Student",back_populates="classroom")