import re,sys,base64,os
d=os.path.dirname(os.path.abspath(__file__))
t=open(os.path.join(d,"src","index.template.html"),encoding="utf-8",newline="").read()
def r(m):
    p=m.group(1);mime=m.group(2)
    data=open(os.path.join(d,"assets",p),"rb").read()
    if mime: return "data:%s;base64,%s"%(mime,base64.b64encode(data).decode())
    return data.decode("utf-8")
t=re.sub(r"@@ASSET:([^:@]+?)(?::([a-z]+/[a-z+\-]+))?@@",r,t)
out=sys.argv[1] if len(sys.argv)>1 else os.path.join(d,"dist","index.html")
os.makedirs(os.path.dirname(out),exist_ok=True)
open(out,"w",encoding="utf-8",newline="").write(t)
print("built",out)
