"""Gera en/index.html a partir de index.html e textos_en.json.
Rode depois de mexer no jogo: python3 _src/build_en.py
Texto novo sem tradução faz o script parar e mostrar o que falta."""
import json,re,sys
from pathlib import Path
aqui=Path(__file__).resolve().parent;raiz=aqui.parent
T=json.loads((aqui/'textos_en.json').read_text(encoding='utf-8'))
s=(raiz/'index.html').read_text(encoding='utf-8');falta=[]
# 1. só a versão em português manda o visitante para o inglês
s,n=re.subn(r'<script>/\* quem chega.*?</script>\n','',s,flags=re.S);assert n==1
# 2. trechos de tela, do maior para o menor
for pt in sorted(T['trechos'],key=len,reverse=True):
    if pt not in s:falta.append('trecho sumiu: '+pt[:90]);continue
    s=s.replace(pt,T['trechos'][pt])
# 3. falas: textos inteiros entre aspas simples
for pt,en in T['falas'].items():
    a="'"+pt+"'"
    if a not in s:falta.append('fala sumiu: '+pt[:90]);continue
    s=s.replace(a,"'"+en.replace("\\'","'").replace("'","\\'")+"'")
# 4. arquivos ficam uma pasta acima
U='https://vieira-security.github.io/they-have-names/'
for a,b in [('<link rel="canonical" href="'+U+'">','<link rel="canonical" href="'+U+'en/">'),('<meta property="og:url" content="'+U+'">','<meta property="og:url" content="'+U+'en/">'),(U+'previa.png',U+'en/preview.png'),
  ('href="favicon','href="../favicon'),('href="icone-192.png"','href="../icone-192.png"'),('href="fonte.woff2"','href="../fonte.woff2"'),('url(fonte.woff2)','url(../fonte.woff2)'),('url(conquistas-1.png)','url(../conquistas-1.png)'),('url(arvore-1.png)','url(../arvore-1.png)')]:
    assert a in s,a;s=s.replace(a,b)
# 5. sobrou português fora dos comentários?
prontos='\n'.join([*T['trechos'].values(),*T['falas'].values()])
limpo=re.sub(r'/\*.*?\*/','',re.sub(r'<style>.*?</style>','',s,flags=re.S),flags=re.S)
for m in re.finditer(r"'(?:[^'\\\n]|\\.)*'|>[^<>{}`$]{3,}<",limpo):
    t=m.group();
    if re.search(r'[ãõçáéíóúâêôà]| (de|da|do|para|com|uma|um|batatas?|você|não|em|por) ',t) and 'Jogar em' not in t and 'They Have Names' not in t and t.strip("'") not in prontos:falta.append('sem tradução: '+t[:120])
for m in re.finditer(r'.{25}[ãõçáéíóúâêôàÃÕÇÁÉÍÓÚÂÊÔ].{25}',limpo):
    if not any(x in m.group() for x in ('Jogar em','Sacré')):falta.append('acento: '+m.group())
if falta:print('\n'.join(falta));sys.exit(1)
(raiz/'en').mkdir(exist_ok=True);(raiz/'en'/'index.html').write_text(s,encoding='utf-8');print('en/index.html pronto,',len(s),'caracteres')
