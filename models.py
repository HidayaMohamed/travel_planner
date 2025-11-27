from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column, Integer, Text, String, Boolean
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine



Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    id = Column(Integer(), primary_key=True)
    name = Column(Text())
    email= Column(Text())
    phone_number = Column(String())

class Destination(Base):
    __tablename__ = "destinations"
    id = Column(Integer(), primary_key=True)
    name = Column(Text)
    in_bucket = Column(Boolean(), default =False)
    category = Column(Text)
    price = Column(Integer)

if __name__ == "__main__":

    engine = create_engine("sqlite:///travelPlanner.db")
    Base.metadata.create_all(engine)


    Session = sessionmaker(engine)
    session = Session()
        
    user1 = User(name="Enock", email="enock@gmail.com", phone_number="0712345678")


    session.add(user1)
    session.commit()

    dest1 = Destination(name="Paris", category="Adventure", price= 1200)

    session.add(dest1)

    session.commit()

    
    # Reading
    # Selecting all that are stored in users table
    users= session.query(User).all()

    print (users)

    # Selecting only certain columns
    names = [name for name in session.query(User.name)]
    print(names)


    # Updating price in dest1 to 1300

    for dest in session.query(Destination):
        dest.price += 100
    session.commit()
    print([(dest.name, dest.price) for dest in session.query(Destination)])

    # Deleting an instance
    query= session.query(User).filter(User.name == "Enock")

    user2= query.first()

    session.delete(user1)
    session.commit() 

    user2= query.first()

    print(user2)
