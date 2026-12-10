import base64
s=open('src.html').read()
for k,f in [('__LOGOW__','academy_logo_white_s.png'),('__LOGO__','academy_logo.png'),('__MARK__','academy_mark.png'),('__MUNI__','muni_hd_s.png')]:
    s=s.replace(k,'data:image/png;base64,'+base64.b64encode(open('../assets/'+f,'rb').read()).decode())
open('../index.html','w').write(s)
