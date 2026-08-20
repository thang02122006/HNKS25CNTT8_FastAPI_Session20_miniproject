from sqlalchemy import Column , Integer , String ,ForeignKey
from database.base import Base
from sqlalchemy.orm import relationship

class Student(Base):
    __tablename__ = "students"
    id = Column(Integer ,primary_key=True , autoincrement=True)
    student_code = Column(String(20),nullable=False , unique= True)
    full_name = Column(String(100), nullable=False)
    email = Column(String(100) , nullable=False)
    class_id = Column(Integer,ForeignKey("classrooms.id"))
    classroom = relationship("ClassRoom",back_populates="student")
    