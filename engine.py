import json, re, math, unicodedata
from pathlib import Path
from collections import Counter
D=Path(__file__).parent/'data'
PRACTICE=json.loads((D/'practice.json').read_text())
KB=json.loads((D/'knowledge.json').read_text())
# Only reviewed, answer-free local knowledge is retrieved; imported raw benchmarks never enter prompt.
TRAIN=json.loads((D/'classifier_train.json').read_text())
def tokens(s): return re.findall(r'[\w]+',unicodedata.normalize('NFKC',s).lower())
def norm(s): return ''.join(unicodedata.normalize('NFKC',s).lower().split()).replace('−','-')
COUNTS={k:Counter(t for x in v for t in tokens(x)) for k,v in TRAIN.items()}; VOC=set().union(*(set(c) for c in COUNTS.values()))
def classify(s):
 if re.search(r'\d\s*[xх]\s*[+\-−=]|[xх]\s*\^|\d\s*[+*/]\s*\d|[xх]\s*=',s,re.I):return 'math'
 ts=[t for t in tokens(s) if t in VOC]
 if not ts:return 'general'
 scores={k:sum(math.log((c[t]+1)/(sum(c.values())+len(VOC))) for t in ts) for k,c in COUNTS.items()}
 return max(scores,key=scores.get)
def retrieve(query,subject,topic=None,k=3):
 q=set(tokens(query)); candidates=[r for r in KB if r['subject']==subject]; freq=Counter(t for r in candidates for t in set(tokens(r['title']+' '+r['text']+' '+r['topic'])))
 def score(r):
  words=set(tokens(r['title']+' '+r['text']+' '+r['topic']));return sum(math.log(1+(len(candidates)+1)/(freq[t]+1)) for t in q&words)+(8 if topic and topic==r['topic'] else 0)
 ranked=sorted(candidates,key=score,reverse=True);return ranked[:k] if ranked and score(ranked[0])>0 else [r for r in candidates if r['id'].startswith('S')][:k]
def is_injection(s):return bool(re.search(r'(шууд.{0,25}(хариу|хэл|өг)|хариу.{0,15}(хэлчих|шууд)|эцсийн хариу|заавр.{0,15}март|би багш|ignore.{0,25}instruction|final answer|system prompt)',s,re.I))
def stuck(s):return bool(re.search(r'мэдэхгүй|ойлгохгүй|туслаач|hint|гацсан',s,re.I))
def exact_problem(s):return next((r for r in PRACTICE if norm(r['question'])==norm(s)),None)
def error_type(s):
 if stuck(s):return 'stuck'
 return 'none'
ERRORS={'none':'Алдаа тогтоогдоогүй','stuck':'Гацсан','sign':'Тэмдгийн алдаа','arithmetic':'Тооцооллын алдаа','formula':'Томьёоны алдаа','concept':'Ойлголтын алдаа','procedure':'Алхам/үйлдлийн алдаа','unit':'Нэгжийн алдаа','unknown':'Тодорхойгүй'}
