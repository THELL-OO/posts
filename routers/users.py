from fastapi import APIRouter, status, Depends, HTTPException, Response
from sqlalchemy.orm import Session
from pydantic import EmailStr
from typing import List
from database import get_db
from utils import hashed
import schemas, models, oauth2

router = APIRouter(
   prefix = '/users',
   tags = ['User']
)

# @router.get("/", response_model=List[schemas.UserOut])
@router.get("/")
def get_users( db: Session = Depends(get_db)):
   user = db.query(models.Users).all()
   
   return user


@router.post("/", status_code=status.HTTP_201_CREATED, response_model=schemas.UserOut)
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
   user_email = db.query(models.Users).filter(models.Users.email == user.email).first() 
   if user_email is not None:
      raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=f'{user_email.email} already exists.')
   hashed_pwd = hashed(user.password)
   user.password = hashed_pwd

   new_user = models.Users(**user.model_dump())
   db.add(new_user)
   db.commit()
   db.refresh(new_user)
   return new_user

@router.get("/{id}", status_code=status.HTTP_200_OK, response_model=schemas.UserOut)
def get_user(id: int, db: Session = Depends(get_db)):
   user = db.query(models.Users).filter(models.Users.id == id).first()
   if user == None:
      raise HTTPException(status_code=404, detail=f'User with id {id} not found!')
   
   return user

@router.delete("/delete/{email}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(email: EmailStr, db: Session = Depends(get_db), current_user = Depends(oauth2.get_current_user)):
   if current_user.email == email:
      deleted_count = db.query(models.Users).filter(models.Users.email == email).delete(synchronize_session=False)
      if deleted_count == 0:
         raise HTTPException(status_code=404, detail=f'not found')
      db.commit()
      return Response(status_code=status.HTTP_204_NO_CONTENT)
   else: 
      raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=f"Not accessible")





