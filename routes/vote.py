from fastapi import APIRouter,HTTPException,Depends,APIRouter
from sqlalchemy.orm import Session
import database as orm
import schemas
import Oauth2
import models

router=APIRouter(tags=['vote'])

@router.post("/vote",status_code=201)
def vote(vote:schemas.vote, db:Session=Depends(orm.get_db),current_user:int=Depends(Oauth2.get_current_user)):
 
    post=db.query(models.Post).filter(models.Post.id==vote.Post_id).first()
    if not post:
        raise HTTPException(404,detail=f"Post with id {vote.Post_id} does not exist")
 
    vote_query=db.query(models.Vote).filter(models.Vote.Post_id==vote.Post_id ,
                                             models.Vote.user_id==current_user.id)
    found_vote=vote_query.first()
    if(vote.direction==1):
        
        if found_vote:
            raise HTTPException(409,detail=f"user {current_user.id} has already voted for Post {vote.Post_id}")
       
        new_vote=models.Vote(Post_id=vote.Post_id,user_id=current_user.id)
        db.add(new_vote)
        db.commit()
        return {"message":"vote added"}
    else:
        if not found_vote :
            raise HTTPException(404,detail="Vote not found")
        vote_query.delete(synchronize_session=False)
        db.commit()
        return {"message":"successfully deleted"}
