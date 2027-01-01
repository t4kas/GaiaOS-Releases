"""Verify the rebuilt, locally signed system bundle, create the release and check the public downloads."""
import hashlib,json,os,subprocess,sys,time,urllib.error,urllib.request
from pathlib import Path
D=Path(__file__).resolve().parent;W=Path(sys.argv[1]);C=json.loads((D/'transport.json').read_text())
REPO='t4kas/GaiaOS-Releases';API='https://api.github.com/repos/'+REPO
VERSION=C['version'];TAG='v'+VERSION;SOURCE=C['source'];PKG=C['bundle']['name']
EXPECTED=C['expected']
FILES={name:(W if name.startswith(PKG) and not name.endswith(('.sig','.map')) else D)/name for name in EXPECTED}
def sha(p):
    with open(p,'rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
for name,digest in EXPECTED.items():assert sha(FILES[name])==digest,name
assert sha(W/PKG)==C['bundle']['sha256'],PKG
for name in ['SHA256SUMS']+[PKG]*(PKG in EXPECTED):
    subprocess.run(['openssl','pkeyutl','-verify','-pubin','-inkey',str(D/'update-key.pub'),'-rawin','-in',str(FILES[name]),'-sigfile',str(FILES[name+'.sig'])],check=True)
for line in (D/'SHA256SUMS').read_text().splitlines():
    digest,name=line.split('  ');assert {PKG:C['bundle']['sha256'],**EXPECTED}[name]==digest,name
conf=W/'system.conf'
conf.write_text('[system]\ncompatible=gaia-debian13-amd64-ab-v1\nbootloader=noop\nbundle-formats=verity\n[keyring]\npath='+str(D/'rauc-cert.crt')+'\ncheck-purpose=codesign\n')
info=json.loads(subprocess.check_output(['rauc','info','--conf='+str(conf),'--output-format=json',str(W/PKG)],text=True))
assert (info['compatible'],info['version'],info['build'])==('gaia-debian13-amd64-ab-v1',VERSION,SOURCE)
if sys.argv[2:]==['--check']:print('checks passed');raise SystemExit(0)
H={'Authorization':'Bearer '+os.environ['GITHUB_TOKEN'],'Accept':'application/vnd.github+json','X-GitHub-Api-Version':'2022-11-28','User-Agent':'GaiaOS-One-Time-Signed-Upload'}
def req(url,data=None,method='GET',size=None):
    h=dict(H)
    if size is not None:h['Content-Type']='application/octet-stream';h['Content-Length']=str(size)
    elif data is not None:h['Content-Type']='application/json';data=json.dumps(data).encode()
    with urllib.request.urlopen(urllib.request.Request(url,data=data,method=method,headers=h),timeout=900) as r:return json.load(r)
# Refuse any existing tag or release; publication is bound to these exact signed bytes.
try:req(API+'/git/ref/tags/'+TAG)
except urllib.error.HTTPError as error:
    if error.code!=404:raise
else:raise SystemExit('Tag already exists')
assert all(r['tag_name']!=TAG for r in req(API+'/releases?per_page=100')),'Release already exists'
release=req(API+'/releases',dict(tag_name=TAG,name='GaiaOS system '+VERSION,body=(D/'release-notes.md').read_text(),draft=True,prerelease=True),'POST')
for name,path in FILES.items():
    for attempt in range(3):
        try:
            done=subprocess.run(['gh','release','upload',TAG,str(path),'--clobber','--repo',REPO],timeout=420,env={**os.environ,'GH_TOKEN':os.environ['GITHUB_TOKEN']})
            if done.returncode==0:break
        except subprocess.TimeoutExpired:print('stalled, retrying',name,flush=True)
    else:raise SystemExit('Upload failed: '+name)
    print('uploaded',name,flush=True)
assets={x['name']:x for x in req(API+'/releases/'+str(release['id'])+'/assets?per_page=100')}
assert set(assets)==set(FILES),'Unexpected assets'
for name,path in FILES.items():
    assert assets[name]['state']=='uploaded' and assets[name]['size']==path.stat().st_size and assets[name]['digest']=='sha256:'+EXPECTED[name],name
req(API+'/releases/'+str(release['id']),{'draft':False},'PATCH')
for name in FILES:
    for attempt in range(20):
        try:
            digest=hashlib.sha256()
            with urllib.request.urlopen('https://github.com/'+REPO+'/releases/download/'+TAG+'/'+name,timeout=300) as r:
                while data:=r.read(1<<20):digest.update(data)
            break
        except urllib.error.HTTPError:time.sleep(3)
    else:raise SystemExit('Anonymous download failed: '+name)
    assert digest.hexdigest()==EXPECTED[name],name
    print('verified',name,flush=True)
