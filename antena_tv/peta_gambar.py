import re,json,sys
x=sys.argv[1]
d=open(x+'/xl/drawings/drawing1.xml').read()
rels=dict(re.findall(r'Id="(rId\d+)"[^>]*Target="../media/([^"]+)"',open(x+'/xl/drawings/_rels/drawing1.xml.rels').read()))
H=85.05*12700
out={}
for a in re.findall(r'<xdr:twoCellAnchor.*?</xdr:twoCellAnchor>',d,re.S):
    (r1,o1),(r2,o2)=[(int(r),int(o)) for r,o in re.findall(r'<xdr:row>(\d+)</xdr:row><xdr:rowOff>(\d+)</xdr:rowOff>',a)]
    c=((r1*H+o1)+(r2*H+o2))/2
    row=int(c//H)+1  # excel row (rows 1-2 differ in height but images start row 3+)
    # correct for header rows heights
    y=lambda r,o: (61.05+25.95)*12700+(r-2)*H+o
    cy=(y(r1,o1)+y(r2,o2))/2
    row=int((cy-(61.05+25.95)*12700)//H)+3
    out.setdefault(row,[]).append(rels[re.search(r'r:embed="(rId\d+)"',a).group(1)])
print(json.dumps(out))
