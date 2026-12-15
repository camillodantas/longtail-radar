#!/usr/bin/env python3
import sys, os, json, base64, mimetypes, urllib.request, urllib.error, uuid
sys.path.insert(0, "/tmp/pylibs")
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from blake3 import blake3
from dynamic_credentials import add_surrogate_to_request, read_json_response
ACCOUNT="0a0873e88b130b80d45c047d1ce433c0"; PROJECT="longtail-radar"
PUBLIC=os.path.join(os.path.dirname(os.path.abspath(__file__)),"public")
BASE="https://api.cloudflare.com/client/v4"
def call(method,path,body=None,ctype="application/json",jwt=None):
    data=body if isinstance(body,(bytes,type(None))) else json.dumps(body).encode()
    req=urllib.request.Request(BASE+path,data=data,method=method,headers={"Content-Type":ctype})
    if jwt: req.add_header("Authorization","Bearer "+jwt)
    else: add_surrogate_to_request(req,"custom.cloudflare",allowed_hosts=["api.cloudflare.com"])
    try:
        with urllib.request.urlopen(req,timeout=120) as r: return r.status,read_json_response(r)
    except urllib.error.HTTPError as e:
        raw=e.read().decode("utf-8","replace")
        try: return e.code,json.loads(raw)
        except Exception: return e.code,{"success":False,"errors":[{"message":raw[:400]}]}
def asset_hash(content,ext): return blake3(base64.b64encode(content)+ext.encode()).hexdigest()[:32]
def main():
    s,out=call("GET",f"/accounts/{ACCOUNT}/pages/projects/{PROJECT}")
    if s==404:
        s,out=call("POST",f"/accounts/{ACCOUNT}/pages/projects",{"name":PROJECT,"production_branch":"main"})
        print("create",s,out.get("success"),(out.get("result") or {}).get("subdomain"))
    else: print("exists",s,(out.get("result") or {}).get("subdomain"))
    files={}
    for root,_,names in os.walk(PUBLIC):
        for n in names:
            full=os.path.join(root,n); rel="/"+os.path.relpath(full,PUBLIC)
            content=open(full,"rb").read(); ext=os.path.splitext(n)[1].lstrip(".")
            files[rel]=(asset_hash(content,ext),content,mimetypes.guess_type(n)[0] or "application/octet-stream")
    print("files",len(files),"bytes",sum(len(v[1]) for v in files.values()))
    s,out=call("GET",f"/accounts/{ACCOUNT}/pages/projects/{PROJECT}/upload-token")
    jwt=out["result"]["jwt"]
    hashes=[v[0] for v in files.values()]
    s,out=call("POST","/pages/assets/check-missing",{"hashes":hashes},jwt=jwt)
    missing=set(out.get("result") or []); print("missing",len(missing))
    # upload in batches
    items=[(h,c,ct) for h,c,ct in files.values() if h in missing]
    for i in range(0,len(items),20):
        payload=[{"key":h,"value":base64.b64encode(c).decode(),"metadata":{"contentType":ct},"base64":True} for h,c,ct in items[i:i+20]]
        s,out=call("POST","/pages/assets/upload",payload,jwt=jwt)
        print("upload batch",i,s,out.get("success"))
        if not out.get("success"): print(json.dumps(out)[:600]); return 1
    s,out=call("POST","/pages/assets/upsert-hashes",{"hashes":hashes},jwt=jwt)
    print("upsert",s,out.get("success"))
    manifest={rel:v[0] for rel,v in files.items()}
    boundary="----duromax"+uuid.uuid4().hex; parts=[]
    for name,val in [("manifest",json.dumps(manifest)),("branch","main"),("commit_dirty","true")]:
        parts.append(f'--{boundary}\r\nContent-Disposition: form-data; name="{name}"\r\n\r\n{val}\r\n')
    worker=open(os.path.join(PUBLIC,"_worker.js"),"rb").read().decode()
    parts.append(f'--{boundary}\r\nContent-Disposition: form-data; name="_worker.js"; filename="_worker.js"\r\nContent-Type: application/javascript\r\n\r\n{worker}\r\n')
    body=("".join(parts)+f"--{boundary}--\r\n").encode()
    s,out=call("POST",f"/accounts/{ACCOUNT}/pages/projects/{PROJECT}/deployments",body,ctype=f"multipart/form-data; boundary={boundary}")
    print("deployment",s,out.get("success"),(out.get("result") or {}).get("url"),(out.get("result") or {}).get("id"))
    if not out.get("success"): print(json.dumps(out)[:800]); return 1
    return 0
if __name__=="__main__": sys.exit(main())
