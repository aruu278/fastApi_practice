from fastapi import APIRouter,HTTPException,Depends
from typing import List
import schemas 
import models as model
import database as orm
from sqlalchemy.orm import Session
from sqlalchemy import func
import Oauth2

router=APIRouter(
    tags=['Post'],
    # Depends= Oauth2.get_current_user
)

@router.get("/getPosts",response_model=List[schemas.PostVotes])
def getPosts(db:Session =Depends(orm.get_db) , currentuser:str=Depends(Oauth2.get_current_user)):
    # posts=db.query(model.Post).all()
  
    posts = (
    db.query(
        model.Post,
        func.count(model.Vote.Post_id).label("votes")
    )
    .outerjoin(model.Vote, model.Post.id == model.Vote.Post_id)
    .group_by(model.Post.id)
    .all() # this return a list/tuple of  [post_object , votes] 
)
    return [  
    {
        "post": post,
        "votes": votes
    }
    for post, votes in posts  #iterate over each tuple and convert them into dictionary 
]  # we return a list as mentioned in the response schema

@router.post("/post",response_model=schemas.PostResponse)
def post(_post:schemas.PostCreate , db:Session =Depends(orm.get_db) , currentuser=Depends(Oauth2.get_current_user) ):
    print(currentuser)
    print(currentuser.id)
    new_post=model.Post(**_post.dict(),owner_id=currentuser.id) # ** unpacking the dictionary and match them with the fields automatically
    print(new_post.owner_id)
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return new_post

@router.get("/getbyid/{id}")
def getbyid(id:int,db:Session=Depends(orm.get_db), currentuser:str=Depends(Oauth2.get_current_user)):
    post=db.query(model.Post).filter(model.Post.id == id).first()
    return {"Post    FOUND":post}

    
@router.get("/delete/{id}")
def delete(id:int,db:Session=Depends(orm.get_db), currentuser:str=Depends(Oauth2.get_current_user)):
    post=db.query(model.Post).filter(model.Post.id == id).first()
    if post is None : raise HTTPException(status_code=404,detail="Post not found")

    if post.owner_id != currentuser.id :
        raise HTTPException(status_code=403,detail="Not Authorized to delete")
    db.delete(post)
    db.commit()
    return {"message":"Post deleted"}

@router.put("/update/{id}" , response_model=schemas.updatedPost)
def updateorm(id:int,post:schemas.updatedPost,db:Session=Depends(orm.get_db), currentuser:str=Depends(Oauth2.get_current_user)):

    
    query = db.query(model.Post).filter(model.Post.id == id) # query objecct

    post_ = query.first() #post object

    if post_ is None:
        raise HTTPException(status_code=404, detail="Post not found")

    if post_.owner_id != currentuser.id:
        raise HTTPException(status_code=403, detail="Not Authorized")

    updated_info = post.dict()

    query.update(updated_info, synchronize_session=False) #update,delete etc works on query object 

    db.commit()

    return query.first()