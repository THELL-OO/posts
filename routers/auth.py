from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security.oauth2 import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from database import get_db
from utils import verify_password
import schemas, models, oauth2



router = APIRouter(
  tags=['Auth']
)




@router.post("/login", status_code=status.HTTP_200_OK, response_model=schemas.Token)
def user_login(details: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):

  user = db.query(models.Users).filter(models.Users.email == details.username).first()
  if user == None:
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f'User with email {details.username}  not registered')
  
  if not verify_password(details.password, user.password):
    raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=f"Password incorrect")
  
  access_token = oauth2.create_access_token(data = {'user_id': user.id})
  return {"access_token": access_token, "token_type": "bearer"}