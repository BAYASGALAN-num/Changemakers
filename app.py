"""Changemakers Socratic AI V3. Single-file FastAPI application."""
import os,json,re,math,uuid,sqlite3,hashlib,secrets,hmac,asyncio,time,logging,unicodedata
from collections import Counter,defaultdict,deque
from pathlib import Path
from fractions import Fraction
from typing import Literal
import httpx
from dotenv import load_dotenv
from fastapi import FastAPI,HTTPException,Request
from fastapi.responses import HTMLResponse
from pydantic import BaseModel,Field

load_dotenv()
app=FastAPI(title="Changemakers Socratic AI V3")
logging.basicConfig(level=logging.INFO)
log=logging.getLogger("socratic")
ROOT=Path(__file__).parent
DB=os.getenv("DB_PATH",str(ROOT/"socratic_v3.db"))
OR_KEY=os.getenv("OPENROUTER_API_KEY","").strip()
ACCESS=os.getenv("APP_ACCESS_CODE","")
ADMIN=os.getenv("ADMIN_ACCESS_CODE","")
PILOT_ACCESS=os.getenv("PILOT_ACCESS_CODE","")
try:PILOT_DAILY_MAX=max(1,min(2000,int(os.getenv("PILOT_DAILY_MAX","120"))))
except ValueError:PILOT_DAILY_MAX=120
PILOT_LIVE=deque()
def authorize_live(request):
 code=request.headers.get("X-Access-Code","")
 if not ACCESS and not PILOT_ACCESS:raise HTTPException(403,"Live AI нэвтрэх код тохируулаагүй.")
 if ACCESS and hmac.compare_digest(code,ACCESS):return "team"
 if not PILOT_ACCESS or not hmac.compare_digest(code,PILOT_ACCESS):raise HTTPException(401,"AI нэвтрэх код буруу.")
 now=time.monotonic()
 while PILOT_LIVE and PILOT_LIVE[0]<now-86400:PILOT_LIVE.popleft()
 if len(PILOT_LIVE)>=PILOT_DAILY_MAX:raise HTTPException(429,"Туршилтын AI хүсэлтийн хоногийн лимит дууссан. Demo-г ашиглана уу.")
 PILOT_LIVE.append(now)
 return "pilot"
SB_URL=os.getenv("SUPABASE_URL","").rstrip("/")
SB_ANON=os.getenv("SUPABASE_ANON_KEY","")
SB_KEY=os.getenv("SUPABASE_SERVICE_ROLE_KEY","")
CLOUD=bool(SB_URL and SB_ANON and SB_KEY)
