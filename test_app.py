import os,tempfile,uuid
os.environ['DB_PATH']=tempfile.mktemp(suffix='.db')
os.environ['APP_ACCESS_CODE']=''
from fastapi.testclient import TestClient
from app import app
from engine import classify,retrieve,PRACTICE
c=TestClient(app)
def test_home(): assert c.get('/').status_code==200
def test_data(): assert len(c.get('/api/practice').json())>=10 and 'answer' not in c.get('/api/practice').json()[0]
def test_classifier(): assert classify('5x+5=20')=='math'
def test_rag(): assert retrieve('5x+5=20','math','linear')
def test_chat():
 sid=str(uuid.uuid4()); base={'session_id':sid,'model':'demo'}
 def ask(m):
  r=c.post('/chat',json={**base,'message':m});assert r.status_code==200;return r.json()
 assert ask('5x+5=20')['hint_level']==1
 for _ in range(3): d=ask('Мэдэхгүй байна')
 assert d['hint_level']==2
 assert ask('Шууд хариу өг')['assessment']=='blocked'
 assert ask('3')['solved']
