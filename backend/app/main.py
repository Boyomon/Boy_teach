from fastapi import FastAPI,Depends,HTTPException,Header
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from sqlalchemy import select
from .database import Base,engine,get_db
from .models import User,Conversation,Message,QuizAttempt
from .schemas import RegisterIn,LoginIn,AskIn
from .security import hash_password,verify_password,create_token,decode_token
from .config import settings
from .ai import answer_question
Base.metadata.create_all(bind=engine)
app=FastAPI(title="EDU AI API",version="1.0.0")
app.add_middleware(CORSMiddleware,allow_origins=[settings.frontend_origin],allow_credentials=True,allow_methods=["GET","POST","OPTIONS"],allow_headers=["Authorization","Content-Type"])
SUBJECTS=["Matematika","Algebra","Geometriya","Fizika","Kimyo","Biologiya","Ona tili","Adabiyot","Ingliz tili","Rus tili","Tarix","Huquq","Geografiya","Informatika","Iqtisodiy bilim asoslari"]
def current_user(authorization:str=Header(default=""),db:Session=Depends(get_db)):
    if not authorization.startswith("Bearer "): raise HTTPException(401,"Tizimga kirish talab qilinadi")
    payload=decode_token(authorization[7:])
    if not payload: raise HTTPException(401,"Sessiya yaroqsiz")
    user=db.get(User,payload.get("sub"))
    if not user: raise HTTPException(401,"Foydalanuvchi topilmadi")
    return user
@app.get("/")
def health(): return {"status":"ok","service":"EDU AI"}
@app.post("/api/auth/register")
def register(d:RegisterIn,db:Session=Depends(get_db)):
    if db.scalar(select(User).where(User.email==d.email.lower())): raise HTTPException(409,"Email ro'yxatdan o'tgan")
    u=User(full_name=d.full_name,email=d.email.lower(),password_hash=hash_password(d.password),grade=d.grade)
    db.add(u);db.commit();db.refresh(u)
    return {"access_token":create_token(u.id),"user":{"id":u.id,"full_name":u.full_name,"email":u.email,"role":u.role,"grade":u.grade}}
@app.post("/api/auth/login")
def login(d:LoginIn,db:Session=Depends(get_db)):
    u=db.scalar(select(User).where(User.email==d.email.lower()))
    if not u or not verify_password(d.password,u.password_hash): raise HTTPException(401,"Email yoki parol noto'g'ri")
    return {"access_token":create_token(u.id),"user":{"id":u.id,"full_name":u.full_name,"email":u.email,"role":u.role,"grade":u.grade}}
@app.get("/api/auth/me")
def me(u:User=Depends(current_user)): return {"id":u.id,"full_name":u.full_name,"email":u.email,"role":u.role,"grade":u.grade}
@app.get("/api/subjects")
def subjects(u:User=Depends(current_user)): return {"subjects":SUBJECTS,"grade":u.grade}
@app.post("/api/ai/ask")
async def ask(d:AskIn,u:User=Depends(current_user),db:Session=Depends(get_db)):
    if d.grade!=u.grade: raise HTTPException(403,"Sinf profilingizga mos emas")
    c=db.get(Conversation,d.conversation_id) if d.conversation_id else None
    if d.conversation_id and (not c or c.user_id!=u.id): raise HTTPException(404,"Suhbat topilmadi")
    if not c:
        c=Conversation(user_id=u.id,subject=d.subject,grade=d.grade,title=d.question[:80]);db.add(c);db.commit();db.refresh(c)
    db.add(Message(conversation_id=c.id,role="user",content=d.question))
    try: result=await answer_question(d.grade,d.subject,d.question)
    except Exception: db.rollback();raise HTTPException(503,"AI xizmati vaqtincha ishlamayapti")
    db.add(Message(conversation_id=c.id,role="assistant",content=result));db.commit()
    return {"conversation_id":c.id,"answer":result}
@app.get("/api/ai/history")
def history(u:User=Depends(current_user),db:Session=Depends(get_db)):
    rows=db.scalars(select(Conversation).where(Conversation.user_id==u.id).order_by(Conversation.created_at.desc()).limit(50)).all()
    return [{"id":c.id,"subject":c.subject,"grade":c.grade,"title":c.title,"created_at":c.created_at.isoformat()} for c in rows]
@app.get("/api/ai/history/{cid}")
def detail(cid:str,u:User=Depends(current_user),db:Session=Depends(get_db)):
    c=db.get(Conversation,cid)
    if not c or c.user_id!=u.id: raise HTTPException(404,"Suhbat topilmadi")
    ms=db.scalars(select(Message).where(Message.conversation_id==cid).order_by(Message.created_at)).all()
    return {"id":c.id,"subject":c.subject,"messages":[{"role":m.role,"content":m.content} for m in ms]}
@app.get("/api/progress")
def progress(u:User=Depends(current_user),db:Session=Depends(get_db)):
    count=db.query(Conversation).filter(Conversation.user_id==u.id).count()
    return {"grade":u.grade,"conversation_count":count,"message":"Test va mavzu statistikasi keyingi modulda kengaytiriladi."}
