from sqlalchemy import create_engine, Column, Integer, String, ForeignKey,Enum
from sqlalchemy.orm import declarative_base, sessionmaker, relationship, session
import random

Base = declarative_base()
engine = create_engine("sqlite:///Dogs.db", connect_args={"check_same_thread": False}, echo=False)
Session = sessionmaker(bind=engine)


class Dog(Base):
    __tablename__ = 'dogs'
    id = Column(Integer, primary_key=True)
    breed_id = Column(Integer, ForeignKey('breeds.id'))
    age = Column(Integer)
    name = Column(String)
    gender = Column(String)
    img_url = Column(String)


class Breed(Base):
    __tablename__ = 'breeds'
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String)
    size = Column(Enum('small', 'medium', 'large'))
    fur_type = Column(Enum('low','moderate','high'))
    activity_level = Column(Enum('couch potato','moderate','athlete'))
    kid_friendly = Column(Enum('tolerant','wary','not good for children'))
    train_difficulty = Column(Enum('excellent','average','difficult'))
    dogs = relationship("Dog", backref="breed")
    feedback = relationship("CVFeedBack", backref="breed")

class CVFeedBack(Base):
    __tablename__ = 'cv_feedback'
    id = Column(Integer, primary_key=True)
    breed_name = Column(String, ForeignKey('breeds.name'))
    dog_id = Column(Integer, ForeignKey('dogs.id'))
    dog_pic = Column(String,ForeignKey('dogs.img_url'))

    dog=relationship("Dog",foreign_keys=[dog_id], backref="cv_feedback")
    dog_photo=relationship("Dog",foreign_keys=[dog_pic], backref="dog_photo")

#список с данными
breed_data = {
    "Afghan": {"size": "large", "fur_type": "high", "activity_level": "moderate", "kid_friendly": "tolerant", "train_difficulty": "difficult"},
    "African Wild Dog": {"size": "large", "fur_type": "low", "activity_level": "athlete", "kid_friendly": "not good for children", "train_difficulty": "difficult"},
    "Airedale": {"size": "large", "fur_type": "moderate", "activity_level": "athlete", "kid_friendly": "tolerant", "train_difficulty": "average"},
    "American Hairless": {"size": "small", "fur_type": "low", "activity_level": "moderate", "kid_friendly": "tolerant", "train_difficulty": "excellent"},
    "American Spaniel": {"size": "medium", "fur_type": "high", "activity_level": "moderate", "kid_friendly": "tolerant", "train_difficulty": "excellent"},
    "Basenji": {"size": "small", "fur_type": "low", "activity_level": "moderate", "kid_friendly": "wary", "train_difficulty": "difficult"},
    "Basset": {"size": "medium", "fur_type": "low", "activity_level": "couch potato", "kid_friendly": "tolerant", "train_difficulty": "difficult"},
    "Beagle": {"size": "small", "fur_type": "low", "activity_level": "athlete", "kid_friendly": "tolerant", "train_difficulty": "average"},
    "Bearded Collie": {"size": "large", "fur_type": "high", "activity_level": "athlete", "kid_friendly": "tolerant", "train_difficulty": "average"},
    "Bermaise": {"size": "large", "fur_type": "high", "activity_level": "moderate", "kid_friendly": "tolerant", "train_difficulty": "excellent"},
    "Bichon Frise": {"size": "small", "fur_type": "high", "activity_level": "moderate", "kid_friendly": "tolerant", "train_difficulty": "excellent"},
    "Blenheim": {"size": "small", "fur_type": "high", "activity_level": "moderate", "kid_friendly": "tolerant", "train_difficulty": "excellent"},
    "Bloodhound": {"size": "large", "fur_type": "low", "activity_level": "moderate", "kid_friendly": "tolerant", "train_difficulty": "difficult"},
    "Bluetick": {"size": "large", "fur_type": "low", "activity_level": "athlete", "kid_friendly": "tolerant", "train_difficulty": "average"},
    "Border Collie": {"size": "medium", "fur_type": "moderate", "activity_level": "athlete", "kid_friendly": "tolerant", "train_difficulty": "excellent"},
    "Borzoi": {"size": "large", "fur_type": "high", "activity_level": "moderate", "kid_friendly": "tolerant", "train_difficulty": "average"},
    "Boston Terrier": {"size": "small", "fur_type": "low", "activity_level": "moderate", "kid_friendly": "tolerant", "train_difficulty": "excellent"},
    "Boxer": {"size": "large", "fur_type": "low", "activity_level": "athlete", "kid_friendly": "tolerant", "train_difficulty": "excellent"},
    "Bull Mastiff": {"size": "large", "fur_type": "low", "activity_level": "couch potato", "kid_friendly": "tolerant", "train_difficulty": "average"},
    "Bull Terrier": {"size": "medium", "fur_type": "low", "activity_level": "athlete", "kid_friendly": "tolerant", "train_difficulty": "average"},
    "Bulldog": {"size": "medium", "fur_type": "low", "activity_level": "couch potato", "kid_friendly": "tolerant", "train_difficulty": "average"},
    "Cairn": {"size": "small", "fur_type": "moderate", "activity_level": "athlete", "kid_friendly": "tolerant", "train_difficulty": "average"},
    "Chihuahua": {"size": "small", "fur_type": "low", "activity_level": "couch potato", "kid_friendly": "wary", "train_difficulty": "average"},
    "Chinese Crested": {"size": "small", "fur_type": "low", "activity_level": "moderate", "kid_friendly": "tolerant", "train_difficulty": "average"},
    "Chow": {"size": "medium", "fur_type": "high", "activity_level": "couch potato", "kid_friendly": "wary", "train_difficulty": "difficult"},
    "Clumber": {"size": "large", "fur_type": "high", "activity_level": "couch potato", "kid_friendly": "tolerant", "train_difficulty": "average"},
    "Cockapoo": {"size": "small", "fur_type": "high", "activity_level": "moderate", "kid_friendly": "tolerant", "train_difficulty": "excellent"},
    "Cocker": {"size": "small", "fur_type": "high", "activity_level": "moderate", "kid_friendly": "tolerant", "train_difficulty": "excellent"},
    "Collie": {"size": "large", "fur_type": "high", "activity_level": "moderate", "kid_friendly": "tolerant", "train_difficulty": "excellent"},
    "Corgi": {"size": "small", "fur_type": "moderate", "activity_level": "moderate", "kid_friendly": "tolerant", "train_difficulty": "excellent"},
    "Coyote": {"size": "medium", "fur_type": "moderate", "activity_level": "athlete", "kid_friendly": "not good for children", "train_difficulty": "difficult"},
    "Dalmation": {"size": "large", "fur_type": "low", "activity_level": "athlete", "kid_friendly": "tolerant", "train_difficulty": "excellent"},
    "Dhole": {"size": "medium", "fur_type": "low", "activity_level": "athlete", "kid_friendly": "not good for children", "train_difficulty": "difficult"},
    "Dingo": {"size": "medium", "fur_type": "low", "activity_level": "athlete", "kid_friendly": "not good for children", "train_difficulty": "difficult"},
    "Doberman": {"size": "large", "fur_type": "low", "activity_level": "athlete", "kid_friendly": "tolerant", "train_difficulty": "excellent"},
    "Elk Hound": {"size": "medium", "fur_type": "high", "activity_level": "athlete", "kid_friendly": "tolerant", "train_difficulty": "average"},
    "French Bulldog": {"size": "small", "fur_type": "low", "activity_level": "couch potato", "kid_friendly": "tolerant", "train_difficulty": "average"},
    "German Sheperd": {"size": "large", "fur_type": "moderate", "activity_level": "athlete", "kid_friendly": "tolerant", "train_difficulty": "excellent"},
    "Golden Retriever": {"size": "large", "fur_type": "high", "activity_level": "moderate", "kid_friendly": "tolerant", "train_difficulty": "excellent"},
    "Great Dane": {"size": "large", "fur_type": "low", "activity_level": "moderate", "kid_friendly": "tolerant", "train_difficulty": "average"},
    "Great Perenees": {"size": "large", "fur_type": "high", "activity_level": "moderate", "kid_friendly": "tolerant", "train_difficulty": "average"},
    "Greyhound": {"size": "large", "fur_type": "low", "activity_level": "athlete", "kid_friendly": "tolerant", "train_difficulty": "average"},
    "Groenendael": {"size": "large", "fur_type": "high", "activity_level": "athlete", "kid_friendly": "tolerant", "train_difficulty": "excellent"},
    "Irish Spaniel": {"size": "large", "fur_type": "high", "activity_level": "athlete", "kid_friendly": "tolerant", "train_difficulty": "average"},
    "Irish Wolfhound": {"size": "large", "fur_type": "moderate", "activity_level": "moderate", "kid_friendly": "tolerant", "train_difficulty": "average"},
    "Japanese Spaniel": {"size": "small", "fur_type": "high", "activity_level": "couch potato", "kid_friendly": "tolerant", "train_difficulty": "average"},
    "Komondor": {"size": "large", "fur_type": "high", "activity_level": "moderate", "kid_friendly": "wary", "train_difficulty": "difficult"},
    "Labradoodle": {"size": "large", "fur_type": "high", "activity_level": "athlete", "kid_friendly": "tolerant", "train_difficulty": "excellent"},
    "Labrador": {"size": "large", "fur_type": "moderate", "activity_level": "athlete", "kid_friendly": "tolerant", "train_difficulty": "excellent"},
    "Lhasa": {"size": "small", "fur_type": "high", "activity_level": "couch potato", "kid_friendly": "wary", "train_difficulty": "difficult"},
    "Malinois": {"size": "large", "fur_type": "low", "activity_level": "athlete", "kid_friendly": "tolerant", "train_difficulty": "excellent"},
    "Maltese": {"size": "small", "fur_type": "high", "activity_level": "couch potato", "kid_friendly": "tolerant", "train_difficulty": "average"},
    "Mex Hairless": {"size": "medium", "fur_type": "low", "activity_level": "moderate", "kid_friendly": "tolerant", "train_difficulty": "average"},
    "Newfoundland": {"size": "large", "fur_type": "high", "activity_level": "couch potato", "kid_friendly": "tolerant", "train_difficulty": "excellent"},
    "Pekinese": {"size": "small", "fur_type": "high", "activity_level": "couch potato", "kid_friendly": "wary", "train_difficulty": "difficult"},
    "Pit Bull": {"size": "medium", "fur_type": "low", "activity_level": "athlete", "kid_friendly": "tolerant", "train_difficulty": "excellent"},
    "Pomeranian": {"size": "small", "fur_type": "high", "activity_level": "moderate", "kid_friendly": "wary", "train_difficulty": "excellent"},
    "Poodle": {"size": "medium", "fur_type": "high", "activity_level": "athlete", "kid_friendly": "tolerant", "train_difficulty": "excellent"},
    "Pug": {"size": "small", "fur_type": "low", "activity_level": "couch potato", "kid_friendly": "tolerant", "train_difficulty": "excellent"},
    "Rhodesian": {"size": "large", "fur_type": "low", "activity_level": "athlete", "kid_friendly": "tolerant", "train_difficulty": "average"},
    "Rottweiler": {"size": "large", "fur_type": "low", "activity_level": "moderate", "kid_friendly": "tolerant", "train_difficulty": "excellent"},
    "Saint Bernard": {"size": "large", "fur_type": "moderate", "activity_level": "couch potato", "kid_friendly": "tolerant", "train_difficulty": "average"},
    "Schnauzer": {"size": "medium", "fur_type": "moderate", "activity_level": "moderate", "kid_friendly": "tolerant", "train_difficulty": "excellent"},
    "Scotch Terrier": {"size": "small", "fur_type": "moderate", "activity_level": "moderate", "kid_friendly": "wary", "train_difficulty": "average"},
    "Shar_Pei": {"size": "medium", "fur_type": "low", "activity_level": "couch potato", "kid_friendly": "not good for children", "train_difficulty": "difficult"},
    "Shiba Inu": {"size": "small", "fur_type": "moderate", "activity_level": "athlete", "kid_friendly": "wary", "train_difficulty": "difficult"},
    "Shih-Tzu": {"size": "small", "fur_type": "high", "activity_level": "couch potato", "kid_friendly": "tolerant", "train_difficulty": "average"},
    "Siberian Husky": {"size": "medium", "fur_type": "moderate", "activity_level": "athlete", "kid_friendly": "tolerant", "train_difficulty": "difficult"},
    "Vizsla": {"size": "large", "fur_type": "low", "activity_level": "athlete", "kid_friendly": "tolerant", "train_difficulty": "excellent"},
    "Yorkie": {"size": "small", "fur_type": "high", "activity_level": "moderate", "kid_friendly": "tolerant", "train_difficulty": "average"},
}

def init_db():
    Base.metadata.create_all(engine)
    local_session = Session()
    try:
        count =local_session.query(Breed).count()
        if count == 0:
            breeds_to_add = []
            for name, attrs in breed_data.items():
                breeds_to_add.append(Breed(
                    name=name,
                    size=attrs['size'],
                    fur_type=attrs['fur_type'],
                    activity_level=attrs['activity_level'],
                    kid_friendly=attrs['kid_friendly'],
                    train_difficulty=attrs['train_difficulty']
                ))

            local_session.add_all(breeds_to_add)
            local_session.commit()
    except Exception as e:
        print(e)
        local_session.rollback()
    finally:
        local_session.close()

def select_breed_info(breed_name=str):
    local_session = Session()
    result = local_session.query(Breed).filter(Breed.name == breed_name).first()
    local_session.close()
    return result

def register_dog(breed=str,img_url=str):
    local_session = Session()
    query= local_session.query(Breed.id).filter(Breed.name == breed).scalar()
    if query is None:
        local_session.rollback()
        local_session.close()
        return
    dog = Dog(
        breed_id=query,
        name=f'dog {int(random.randint(1, 10*10))}',
        age=random.randint(1, 5),
        gender=random.choice(['male', 'female']),
        img_url=img_url
    )

    local_session.add(dog)
    local_session.commit()
    print(dog.id,dog.breed_id,dog.name, dog.age, dog.gender)
    logging(dog_id=dog.id, dog_pic=dog.img_url, breed_name=breed)
    local_session.close()

def logging(dog_id=int,dog_pic=str,breed_name=str):
    local_session = Session()
    new_log = CVFeedBack(
        dog_id=dog_id,
        dog_pic=dog_pic,
        breed_name=breed_name
    )
    local_session.add(new_log)
    local_session.commit()
    local_session.close()

