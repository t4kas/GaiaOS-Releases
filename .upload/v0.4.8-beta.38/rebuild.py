"""Rebuild the exact locally signed system Beta bundle from the previous public bundle plus the new blocks.

Runs in a Debian 13 container without any token. Every input and the result are pinned by hash.
"""
import hashlib,json,mmap,os,struct,subprocess,sys,urllib.request
from pathlib import Path
D=Path(sys.argv[1]);W=Path(sys.argv[2]);C=json.loads((D/'transport.json').read_text());B=4096
def sha(p):
    with open(p,'rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def joined(name):
    path=W/name
    with path.open('wb') as out:
        for part in C[name]['parts']:out.write((D/'chunks'/part).read_bytes())
    assert sha(path)==C[name]['sha256'],name
    return path
base=W/'base.raucb'
if not base.exists():
    with base.open('wb') as out:
        for url in C['base']['urls']:
            with urllib.request.urlopen(url,timeout=300) as r:
                while data:=r.read(1<<20):out.write(data)
assert sha(base)==C['base']['sha256'],'base bundle'
# The public base is only read as data; nothing in it is executed.
subprocess.run(['unsquashfs','-no-progress','-d',str(W/'base'),str(base),'rootfs.ext4'],check=True,stdout=subprocess.DEVNULL);base.unlink()
blocks=joined('blocks.xz');subprocess.run(['xz','-d','-T0',str(blocks)],check=True)
index=joined('map.zst');subprocess.run(['zstd','-q','-d','--rm',str(index)],check=True)
entries=struct.unpack('<%dI'%(C['size']//B),(W/'map').read_bytes())
content=W/'content';content.mkdir();root=content/'rootfs.ext4'
with (W/'base/rootfs.ext4').open('rb') as b,(W/'blocks').open('rb') as l,root.open('wb') as out:
    old=mmap.mmap(b.fileno(),0,access=mmap.ACCESS_READ);new=mmap.mmap(l.fileno(),0,access=mmap.ACCESS_READ)
    for e in entries:
        if e==0xffffffff:out.seek(B,1);continue
        source,i=(new,e&0x7fffffff) if e&0x80000000 else (old,e)
        out.write(source[i*B:(i+1)*B])
    out.truncate(C['size'])
assert sha(root)==C['rootfs_sha256'],'rootfs'
(W/'base/rootfs.ext4').unlink();(W/'blocks').unlink()
(content/'manifest.raucm').write_text(C['manifest'])
# RAUC's list of block hashes, from which a console sees what it already has.
with root.open('rb') as image,(content/'rootfs.ext4.block-hash-index').open('wb') as out:
    while data:=image.read(B*1024):
        for o in range(0,len(data),B):out.write(hashlib.sha256(data[o:o+B]).digest())
for path in content.iterdir():path.chmod(0o644)
content.chmod(0o700)
for name,stamp in C['times'].items():os.utime(content/name,(stamp,stamp))
bundle=W/C['bundle']['name']
subprocess.run(['mksquashfs',str(content),str(bundle),'-all-root','-noappend','-no-progress','-no-xattrs','-mkfs-time',str(C['mkfs_time']),*C['compression']],check=True,stdout=subprocess.DEVNULL)
root.unlink()
# The signed tail (RAUC verity tree and signature) follows the squashfs.
with bundle.open('r+b') as out:
    out.truncate(C['squashfs_bytes']);out.seek(C['squashfs_bytes']);out.write(joined('tail').read_bytes())
assert bundle.stat().st_size==C['bundle']['size'] and sha(bundle)==C['bundle']['sha256'],'bundle differs from the signed one'
with bundle.open('rb') as f:
    for part in C['parts']:
        with (W/part['name']).open('wb') as out:
            left=part['size']
            while left:
                data=f.read(min(left,1<<20));out.write(data);left-=len(data)
        assert sha(W/part['name'])==C['expected'][part['name']],part['name']
print('rebuilt',bundle.name,C['bundle']['sha256'])
