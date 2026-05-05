from itertools import count
import logging
from fastapi import APIRouter, Depends, status, HTTPException, Response
from sqlalchemy.orm import Session
from typing import List, Optional
from sqlalchemy.sql import func
from database import get_db
import models, schemas, oauth2

router = APIRouter(
  prefix = '/posts',
  tags = ['posts']
)


# @router.get("/", response_model=List[schemas.PostResponse])
@router.get("/", response_model=List[schemas.PostOut])
def get_posts(db: Session  = Depends(get_db), limit: int = 10, skip: int  = 0, search: Optional[str] = ""):
   try:
      # posts_query = db.query(models.Posts).filter(models.Posts.title.contains(search)).limit(limit).offset(skip)
      # posts = posts_query.all()
      results = db.query(models.Posts, func.count(models.Votes.post_id).label("votes")).join(models.Votes, models.Votes.post_id == models.Posts.id, isouter=True).group_by(models.Posts.id).filter(models.Posts.title.contains(search)).limit(limit).offset(skip).all()
      # print(results.posts)
      posts_with_votes = []
      for posts, votes in results:
         posts_with_votes.append({
            "post": posts,
            "vote": votes
         })
      return posts_with_votes
   
   except Exception as e:
      logging.error(f"Error {e}")
      raise HTTPException(status_code=500, detail="Internal Server Error")



@router.post("/", status_code=status.HTTP_201_CREATED, response_model=schemas.PostResponse)
def create_posts(post: schemas.PostCreate, db: Session = Depends(get_db), current_user = Depends(oauth2.get_current_user)):

   new_post = models.Posts(**post.model_dump(), owner_id = current_user.id)
   db.add(new_post)
   db.commit()
   db.refresh(new_post)
   return new_post


@router.get("/{id}", response_model=schemas.PostOut)
def get_post(id: int, db: Session = Depends(get_db), current_user = Depends(oauth2.get_current_user)):
   
   # post = db.query(models.Posts).filter(models.Posts.id == id).first()

   post = db.query(models.Posts, func.count(models.Votes.post_id).label("votes")).join(models.Votes, models.Votes.post_id == models.Posts.id, isouter=True).group_by(models.Posts.id).filter(models.Posts.id == id).first()

   if not post:
      raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f'Post with id {id} not found') 

   # results = db.query(models.Posts, func.count(models.Votes.post_id).label("votes")).join(models.Votes, models.Votes.post_id == models.Posts.id, isouter=True).group_by(models.Posts.id).filter(models.Posts.id == id).first()
   # if not results:
   #    raise HTTPException(status_code=404, detail=f"Post with id {id} was not found")
   
   # post_obj, vote_count = results
   # dict = {"post":post_obj, "vote":vote_count}
   # return dict
   return post
   


@router.delete("/delete/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_post(id: int, db: Session = Depends(get_db), current_user = Depends(oauth2.get_current_user)):
  
   post_query = db.query(models.Posts).filter(models.Posts.id == id)
   post_data = post_query.first()
   if post_data == None:
      raise HTTPException(status_code=404, detail=f'Post not found')
   if post_data.owner_id != current_user.id:
      raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=f"You can't delete other posts!")
   post_query.delete(synchronize_session=False)
   db.commit()
   return Response(status_code=status.HTTP_204_NO_CONTENT)



@router.put("/update/{id}", status_code=status.HTTP_200_OK, response_model=schemas.PostResponse)
def update_post(id:int, post:schemas.PostCreate, db: Session = Depends(get_db), current_user = Depends(oauth2.get_current_user)):

   post_query = db.query(models.Posts).filter(models.Posts.id == id)
   post_data = post_query.first()
   if post_data == None:
      raise HTTPException(status_code=404, detail=f'post with id {id} does not exist')
   if post_data.owner_id != current_user.id:
      raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=f"You can only update your post")
   post_query.update(post.model_dump(), synchronize_session=False)
   db.commit()

   return post_query.first()




