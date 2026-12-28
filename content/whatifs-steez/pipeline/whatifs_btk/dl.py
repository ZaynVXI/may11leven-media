import json,subprocess,os,glob
L={}
for f in glob.glob('/tmp/claude-tool-results/f8ade06e-69e0-565b-a4c4-df0b8ab79742/*.txt'):
    try: d=json.load(open(f))
    except: continue
    if d.get('flow_id')!='hIe1qVUvYRCXUgwSMl4f' and not any(True for _ in []): pass
    for g in d.get('generation_links',[]) or []: L[g['generation_id']]=g['download_url']
env=dict(os.environ,SSL_CERT_FILE=os.path.expanduser('~/.ccr/ca-bundle.crt'))
ids=json.load(open('ids.json'))
for out,(s,g) in ids.items():
    if os.path.exists(out) and os.path.getsize(out)>1000: continue
    if g in L: subprocess.run(['curl','-sL','-o',out,L[g]],env=env); print('got',out)
    else: print('missing',out)
