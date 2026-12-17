import re,sys
L='/tmp/claude-0/s/372151533108/scratchpad/libs/'
qr=open(L+'x_qrcode-generator-1.4.4.tgz/package/qrcode.js').read()
jq=open(L+'x_jsqr-1.4.0.tgz/package/dist/jsQR.js').read()
common=open('src/common.js').read(); css=open('src/style.css').read()
def build(src,out,subs):
    t=open(src).read()
    t=t.replace('/*STYLE*/',css)
    for k,v in subs.items(): t=t.replace('/*%s*/'%k,v.replace('</script>','<\\/script>'))
    open(out,'w').write(t)
build('src/admin.html','index.html',{'FONTS':open('src/fonts.css').read(),'QRLIB':qr,'COMMON':common})
build('src/scan.html','scan.html',{'JSQR':jq,'COMMON':common})
