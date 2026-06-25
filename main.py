import os
from fastapi import FastAPI, Request, Form, Depends, responses, status
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session
import database

app = FastAPI()

current_directory = os.path.dirname(os.path.abspath(__file__))
static_directory = os.path.join(current_directory, "static")
app.mount("/static", StaticFiles(directory=static_directory), name="static")

templates = Jinja2Templates(directory="templates")

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/")
def landing(request: Request):
    return templates.TemplateResponse(request=request, name="landing.html", context={})

@app.get("/register")
def register_page(request: Request):
    return templates.TemplateResponse(request=request, name="register.html", context={})

@app.post("/register")
def register_user(
    request: Request, 
    username: str = Form(...), 
    email: str = Form(...), 
    password: str = Form(...), 
    db: Session = Depends(get_db)
):
    existing_user = db.query(database.AdminUser).filter(database.AdminUser.username == username).first()
    if existing_user:
        return templates.TemplateResponse(request=request, name="register.html", context={"error": "Username already taken"})
    
    new_user = database.AdminUser(username=username, email=email, hashed_password=password)
    db.add(new_user)
    db.commit()
    return responses.RedirectResponse(url="/login", status_code=status.HTTP_303_SEE_OTHER)

@app.get("/login")
def login_page(request: Request):
    return templates.TemplateResponse(request=request, name="login.html", context={})

@app.post("/login")
def login_user(
    request: Request, 
    username: str = Form(...), 
    password: str = Form(...), 
    db: Session = Depends(get_db)
):
    user = db.query(database.AdminUser).filter(
        database.AdminUser.username == username, 
        database.AdminUser.hashed_password == password
    ).first()
    
    if not user:
        return templates.TemplateResponse(request=request, name="login.html", context={"error": "Invalid credentials"})
    
    return responses.RedirectResponse(url=f"/profile/{user.username}", status_code=status.HTTP_303_SEE_OTHER)

@app.get("/profile/{username}")
def profile(request: Request, username: str, db: Session = Depends(get_db)):
    user = db.query(database.AdminUser).filter(database.AdminUser.username == username).first()
    return templates.TemplateResponse(request=request, name="profile.html", context={"user": user})