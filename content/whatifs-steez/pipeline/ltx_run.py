import os,sys,shutil
from gradio_client import Client, handle_file
os.environ['SSL_CERT_FILE']=os.path.expanduser('~/.ccr/ca-bundle.crt')
tok=open(os.path.expanduser('~/.hf_token')).read().strip()
c=Client('Lightricks/LTX-2.5', token=tok)
img,out,prompt=sys.argv[1:4]
v,*_=c.predict(prompt=prompt,image_path=handle_file(img),height=1472,width=832,duration_s=4.0,seed=7,decoder='conv',auto_len=False,randomize_seed=False,do_enhance=False,api_name='/run')
p=v['video'] if isinstance(v,dict) else v
shutil.copy(p,out); print('ok',out)
