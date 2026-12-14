import csv,os,sys
old=list(csv.DictReader(open('/home/user/Transformers-MPF/rom/rom_data/dmd/deffs.csv')))
rs={}
for r in csv.DictReader(open('render_summary.csv')):
    if r['variant']=='0': rs[int(r['deff_id'])]=r
out=[];n=0
for r in old:
    i=int(r['deff']); d='deffs/deff_%03d'%i
    s=rs.get(i)
    if s and os.path.exists(d+'/draws.csv'):
        dr=list(csv.DictReader(open(d+'/draws.csv')))
        so=list(csv.DictReader(open(d+'/sounds.csv'))) if os.path.exists(d+'/sounds.csv') else []
        im=[];tx=[]
        for x in dr:
            if x['kind'].startswith('image') and x['arg'] not in im: im.append(x['arg'])
            if x['kind']=='text' and x['arg'] not in tx: tx.append(x['arg'])
        sd=[]
        for x in so:
            if x['arg'] not in sd: sd.append(x['arg'])
        r.update(capture='replay',frames=s['unique_frames'],pages=s['flips'],
          ended_ms=('%.1f'%(int(s['ticks'])*16) if s['end']!='cap' else ''),
          sounds=' '.join(sd),images=' '.join(im),texts=' | '.join(tx));n+=1
    out.append(r)
w=csv.DictWriter(open(sys.argv[1],'w',newline=''),fieldnames=list(old[0].keys()));w.writeheader();w.writerows(out);print(n,len(out))
