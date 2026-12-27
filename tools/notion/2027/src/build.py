import base64,subprocess,sys
B='../../../../brand/fonts/'
def f(n,file,extra=''):
  subprocess.run(['pyftsubset',B+file,'--unicodes=U+20-7E,U+B7,U+D7,U+2212,U+2019,U+2013','--flavor=woff2','--output-file=/tmp/'+n+'.woff2','--layout-features=kern,liga,tnum'],check=True)
  return "@font-face{font-family:%s;src:url(data:font/woff2;base64,%s)}"%(n,base64.b64encode(open('/tmp/'+n+'.woff2','rb').read()).decode())
F=f('M','marcellus-latin-400-normal.woff2')+f('MSC','marcellus-sc-latin-400-normal.woff2')+f('HG','hanken-grotesk-latin-400-normal.woff2')
T={'year':'The year','focus':'Focus','train':'Training','wheel':'Life wheel'}
for k in sys.argv[1:] or T:
  h=f"<!doctype html><html lang=\"en\"><head><meta charset=\"utf-8\"><meta name=\"viewport\" content=\"width=device-width,initial-scale=1\"><title>{T[k]}</title><style>{F}{open('base.css').read()}</style></head><body>{open(k+'.html').read()}<script>{open('base.js').read()}{open(k+'.js').read()}</script></body></html>"
  open('../'+k+'.html','w').write(h);print(k,len(h.encode()))
