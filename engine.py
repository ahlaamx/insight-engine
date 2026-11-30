import json,pathlib,re,collections
p=pathlib.Path(__file__).parent
THEMES={'Onboarding':['setup','onboarding','instructions','start'],'Search':['search','filter','find','results'],'Performance':['slow','loading','crash','freeze'],'Trust':['privacy','permission','trust','security'],'Reporting':['report','export','dashboard','metrics']}
def analyze(records):
 out=[]
 for r in records:
  words=set(re.findall(r'[a-z]+',r['text'].lower())); tags=[k for k,v in THEMES.items() if words.intersection(v)]; out.append({**r,'themes':tags or ['Other']})
 return out
def summarize(rows):
 return [{'theme':t,'mentions':len(a),'evidence':[{'id':r['id'],'quote':r['text']} for r in a]} for t in THEMES.keys()|{'Other'} if (a:=[r for r in rows if t in r['themes']])]
if __name__=='__main__':
 records=json.loads((p/'feedback.json').read_text()); assert len({r['id'] for r in records})==len(records); rows=analyze(records); insights=sorted(summarize(rows),key=lambda x:(-x['mentions'],x['theme'])); (p/'insights.json').write_text(json.dumps(insights,indent=2)); print([(x['theme'],x['mentions']) for x in insights]); assert all(e['quote']==next(r['text'] for r in records if r['id']==e['id']) for x in insights for e in x['evidence']); assert analyze([{'id':'test','text':'Search and export'}])[0]['themes']==['Search','Reporting']; assert analyze([{'id':'test','text':'Hello'}])[0]['themes']==['Other']; print('Evidence and classification tests passed')
