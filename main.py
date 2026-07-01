from  fastapi import FastAPI 
import models    #IMPORT THE MODEL OF OUR TABLE
from database import engine # CONNECT SQLALCHMEY WITH DATABASE 
from routes.user import router as user_router

from routes.post import router as auth
from routes.vote import router as vote

app=FastAPI()
models.Base.metadata.create_all(bind=engine)


app.include_router(user_router)

app.include_router(auth)
app.include_router(vote)