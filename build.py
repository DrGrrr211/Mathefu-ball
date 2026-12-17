import sys
src='src/'
s=open(src+'app.html').read()
def js(p): return open(p).read().replace('</script','<\\/script')
s=s.replace('/*QRCODE*/',js('lib/qrcode.js'),1)
s=s.replace('/*PEERJS*/',js('lib/peerjs.min.js'),1)
s=s.replace('/*QUESTIONS*/',js(src+'questions.js'),1)
open('index.html','w').write(s)
print(len(s))
