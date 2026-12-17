# Builds report/index.html from _src/index.src.html: inlines the map SVG and the Trustpilot reviews.
import json, os
D=os.path.dirname(os.path.abspath(__file__))
s=open(D+'/index.src.html').read()
s=s.replace('{{MAP}}',open(D+'/map.svg').read())
tp=json.load(open(D+'/tp.json'))
s=s.replace('{{TP}}',json.dumps([[h,p,[b[0] if b else '']] for h,p,b in tp],ensure_ascii=False))
open(D+'/../index.html','w').write(s); print('built',len(s))
