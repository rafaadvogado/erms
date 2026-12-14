import json,subprocess,sys,os
sys.path.insert(0,'/home/claude/erms/instagram')
from gerar_video import falar
r=json.load(open('roteiro.json'));os.makedirs('a',exist_ok=True)
jobs=[]
n=0
for ci,c in enumerate(r['cenas']):
  for fi,(h,t) in enumerate(c['falas']):
    jobs.append((n,ci,h,falar(t).replace('ponto adv ponto br','ponto a dê vê ponto bê érre').replace('arroba rafaadvogado','arroba rafa advogado')));n+=1
from concurrent.futures import ThreadPoolExecutor
def run(j):
  n,ci,h,t=j; v=r['hosts'][h]['voz']
  subprocess.run([sys.executable,'-m','piper','-m',f'/home/claude/tts/{v}.onnx','--length-scale','0.88','--sentence-silence','0.15','-f',f'a/{n:03d}.wav'],input=t.encode(),check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
with ThreadPoolExecutor(2) as ex: list(ex.map(run,jobs))
tot=0
for n,*_ in jobs:
  d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'a/{n:03d}.wav'],capture_output=True,text=True).stdout);tot+=d
print(len(jobs),round(tot,1))
