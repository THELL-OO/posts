from fastapi import APIRouter, Depends, status, HTTPException
from sqlalchemy.orm import Session
from database import get_db
import schemas, models, oauth2

router = APIRouter(
  prefix="/vote", 
  tags=['Vote']
)

@router.post("/", status_code=status.HTTP_201_CREATED)
def vote(vote: schemas.Vote, db: Session = Depends(get_db), current_user = Depends(oauth2.get_current_user)):

    post = db.query(models.Posts).filter(models.Posts.id == vote.post_id).first()

    if post == None:
      raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Post with id {vote.post_id} not found!!")
    
    vote_query =  db.query(models.Votes).filter(models.Votes.post_id == vote.post_id, models.Votes.user_id == current_user.id)
    existing_vote = vote_query.first()

    if (vote.dir == True):
      if existing_vote != None:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Already present")
      new_vote = models.Votes(post_id=vote.post_id, user_id=current_user.id)
      db.add(new_vote)
      db.commit()
      db.refresh(new_vote)
      return "Voted added successfully"
    
    if (vote.dir == False):
      if existing_vote == None:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Already not present")
      vote_query.delete(synchronize_session=False)
      db.commit()
      return "Voted deleted successfully"
      