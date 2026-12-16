import gzip,json,lzma
a=sorted(json.load(gzip.open('part0.gz'))+json.load(gzip.open('part1.gz')))
with lzma.open('cuts.xz','wt') as f:json.dump(a,f,separators=(',',':'))
