import base64,os
here=os.path.dirname(os.path.abspath(__file__))
s=open(os.path.join(here,'recruits_src.html')).read()
for k,f in [('__MARK__','academy_mark.png'),('__MUNI__','muni_hd_s.png')]:
    s=s.replace(k,'data:image/png;base64,'+base64.b64encode(open(os.path.join(here,'..','assets',f),'rb').read()).decode())
os.makedirs(os.path.join(here,'..','recruits'),exist_ok=True)
open(os.path.join(here,'..','recruits','index.html'),'w').write(s)
