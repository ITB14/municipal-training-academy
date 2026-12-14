# Builds both apps from src.html and the logos in ../assets
#   ../index.html             -> municipality staff platform
#   ../institutes/index.html  -> standalone training institutes portal
import base64,os
src=open('src.html',encoding='utf-8').read()
def bld(app,title,out):
    s=src.replace("'__APP__'","'%s'"%app).replace('__TITLE__',title)
    for k,f in [('__LOGOW__','academy_logo_white_s.png'),('__LOGO__','academy_logo.png'),('__MARK__','academy_mark.png'),('__MUNI__','muni_hd_s.png')]:
        s=s.replace(k,'data:image/png;base64,'+base64.b64encode(open('../assets/'+f,'rb').read()).decode())
    os.makedirs(os.path.dirname(out) or '.',exist_ok=True);open(out,'w',encoding='utf-8').write(s)
bld('staff','نموذج أكاديمية التدريب البلدي','../index.html')
bld('inst','بوابة معاهد التدريب · أكاديمية التدريب البلدي','../institutes/index.html')
