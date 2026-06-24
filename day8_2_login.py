""" # /login/

userid='user'       # 틀리면 로그인 실패
password='1234'     # 틀리면 비밀번호가 다릅니다

# 둘 다 맞으면 로그인 성공


class Login(BaseModel):
    userid : str
    password : str

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel


app = FastAPI()     # 인스턴스 생성
templates = Jinja2Templates(directory="templates")


@app.post('/login/')
async def login(login:Login) -> dict:
    if userid != 'user':
        return {'로그인':'😵로그인 실패!'}
    elif password != '1234':
        return {'로그인':'😵비밀번호가 다릅니다!'}
    else:
        return {'로그인':'😁로그인 성공--!!!'}
    

 """

#==========================================================================

from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    #allow_origins=["http://localhost:5173"],  # React 개발 서버만 허용(허용할 출처) / 이렇게 두면 제한이 많아져서 지금은 *로 대체
    allow_origins=["*"],     # 이건 전부 다 허용
    allow_credentials=True,  #(인증정보 허용, 쿠키, jWT토큰 등등)
    allow_methods=["*"],     #허용할 HTTP메서드(get, post, patch, put, delete) / 모두 받아들이겠다
    allow_headers=["*"],     #허용할 http헤더(Content-Type, Authorization)
)


class Login(BaseModel):
    userid : str
    password : str

USERID = 'user'
PASSWORD = '1234'

@app.post('/login/')
async def login(login:Login):
    if login.userid != USERID:
        return {'message':'🤦‍♀️🤦‍♂️사용자 아이디가 잘못되었습니다.🤦‍♀️🤦‍♂️'}
    if login.password != PASSWORD:
        return {'message':'🤦‍♀️🤦‍♂️비밀번호가 다릅니다.🤦‍♀️🤦‍♂️'}
    return {'message':'😁😊로그인 성공!😁😊'}


