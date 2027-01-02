#!/usr/bin/env python3
"""Sorts the photos a client gives, before anything is designed. It only reads them.

  python -X utf8 material.py <folder> [--out material.json] [--sheet sheet.jpg] [--also <records.md>]

For each photo: real size after rotation, orientation, sharpness, light, the largest safe use, near-duplicates, where
colour and detail sit, and every sign that it may be a picture made by AI or bought from a stock library. Signs are not
proof: what stays "unknown" must be asked. Needs Pillow."""
import argparse,json,os,re,sys
try:from PIL import Image,ImageDraw,ImageFilter,ImageOps,ImageStat
except ImportError:sys.exit('Pillow is missing: pip install pillow')
Image.MAX_IMAGE_PIXELS=120_000_000
EXT=('.jpg','.jpeg','.png','.webp','.avif','.tif','.tiff','.bmp');SKIP={'node_modules','.git','dist','build','.cache'}
AI=re.compile(rb'(?i)midjourney|dall-?e|stable.?diffusion|trainedAlgorithmicMedia|firefly|imagen|flux\.1|comfyui|openai|gpt-image|generative|ideogram|leonardo\.ai|nano.?banana')
STOCK=re.compile(r'(?i)shutterstock|istock|getty|adobe.?stock|depositphotos|dreamstime|unsplash|pexels|pixabay|freepik')
GEN=re.compile(r'(?i)generated|gemini|chatgpt|dall|midjourney|visuali[sz]ation|render|mockup|(^|[-_ ])ai([-_ .]|$)')
def main():
    a=argparse.ArgumentParser();a.add_argument('folder');a.add_argument('--out');a.add_argument('--sheet');a.add_argument('--also',action='append',default=[]);o=a.parse_args()
    if not os.path.isdir(o.folder):sys.exit('Not a folder: '+o.folder)
    notes='\n'.join(open(f,encoding='utf8',errors='replace').read() for f in o.also);rows=[];bad=[]
    for r,d,fs in os.walk(o.folder):
        d[:]=sorted(x for x in d if x not in SKIP and not x.startswith('.'))
        for n in sorted(fs):
            if not n.lower().endswith(EXT):continue
            p=os.path.join(r,n)
            if os.path.islink(p):continue
            try:
                with Image.open(p) as im:
                    ex=im.getexif();cam=' '.join(str(ex.get(t,'')) for t in(271,272)).strip('\x00 ');soft=str(ex.get(305,''));meta=(' '.join(f'{k} {v}' for k,v in im.info.items() if isinstance(v,str)))[:20000]
                    im=ImageOps.exif_transpose(im)
                    if im.width<300 or im.height<200:continue
                    alpha=im.mode in('RGBA','LA') and im.getchannel('A').getextrema()[0]<250
                    w,h=im.size;t=im.convert('RGB');t.thumbnail((1000,1000));g=t.convert('L')
            except Exception as e:bad.append(f'{n}: {type(e).__name__}');continue
            with open(p,'rb') as f:raw=f.read(3_000_000)
            # edges of the sharpest part: a soft background is not a soft photo
            e=g.filter(ImageFilter.Kernel((3,3),(0,1,0,1,-4,1,0,1,0),scale=1,offset=128));W,H=e.size
            sh=sorted(ImageStat.Stat(e.crop((W*i//4,H*j//4,W*(i+1)//4,H*(j+1)//4))).stddev[0] for i in range(4) for j in range(4))[-3]
            hi=g.histogram();N=sum(hi);light=ImageStat.Stat(g).mean[0];burnt=sum(hi[250:])/N;black=sum(hi[:6])/N
            k=g.resize((9,8));px=k.tobytes();dh=sum((px[y*9+x]>px[y*9+x+1])<<(y*8+x) for y in range(8) for x in range(8))
            # calm side: where words could go
            b=[ImageStat.Stat(e.crop(c)).stddev[0] for c in((0,0,W//2,H),(W//2,0,W,H),(0,0,W,H//3),(0,H*2//3,W,H))];calm=('left','right','top','bottom')[b.index(min(b))]
            why=[]
            if AI.search(raw) or AI.search((meta+soft).encode()):why.append('its data names an AI tool')
            if GEN.search(os.path.splitext(n)[0]):why.append('its name suggests it')
            if notes and re.search(re.escape(os.path.splitext(n)[0].replace('-1200w','').replace('-800w',''))+r'\.',notes):why.append('the record you gave names it, check there')
            stock=bool(STOCK.search(n) or STOCK.search(meta))
            origin='generated?' if why else 'stock?' if stock else 'camera' if cam and cam.strip() else 'unknown'
            use='full screen' if w>=1600 and h>=900 else 'full screen on a phone, half a desktop screen' if h>=1400 and w>=1000 else 'half a screen' if w>=900 else 'card' if w>=560 else 'small only'
            flags=[x for x,c in(('soft',sh<9),('dark',light<45),('washed out',light>205 or burnt>.2),('deep black areas',black>.35),('transparent',alpha)) if c]
            rows.append(dict(file=os.path.relpath(p,o.folder).replace('\\','/'),width=w,height=h,shape='wide' if w>h*1.15 else 'tall' if h>w*1.15 else 'square',use=use,origin=origin,why=why,camera=cam,sharpness=round(sh,1),light=round(light),calm=calm,flags=flags,same_as=None,_h=dh,_t=t))
    rows.sort(key=lambda r:-r['width']*r['height'])
    for i,r in enumerate(rows):
        for q in rows[:i]:
            if q['same_as'] is None and bin(q['_h']^r['_h']).count('1')<=5 and abs(q['width']/q['height']-r['width']/r['height'])<.06:
                r['same_as']=q['file']
                for z in r['why']:
                    if z not in q['why']:q['why'].append(z);q['origin']='generated?'
                if q['why'] and not r['why']:r['why']=q['why'];r['origin']='generated?'
                break
    U=[r for r in rows if not r['same_as']]
    safe=lambda s:re.sub(r'[\x00-\x1f\x7f-\x9f\u200b-\u200f\u2028-\u202e\u2066-\u2069]',' ',str(s))[:160]  # file names and photo data are outside text
    print(f"{len(rows)} photos, {len(U)} different, {len(bad)} could not be read");[print('  unreadable',safe(b)) for b in bad]
    for o_,t in(('camera','FROM A CAMERA (real)'),('unknown','UNKNOWN, ask the client'),('stock?','PERHAPS STOCK, ask for the licence'),('generated?','PERHAPS MADE BY AI, not proof of work done')):
        L=[r for r in U if r['origin']==o_]
        if L:
            print(f'\n{t}: {len(L)}')
            for r in L:print(f"  {safe(r['file'])}  {r['width']}x{r['height']}  {r['use']}; calm side: {r['calm']}"+(f"; {safe(', '.join(r['flags']))}" if r['flags'] else '')+(f"; {safe(', '.join(r['why']))}" if r['why'] else ''))
    if not any(r['use']=='full screen' and r['origin'] in('camera','unknown') for r in U):print('\nNo real photo is large enough for a full desktop screen: draw the scene, use a tall photo on half the screen, or ask for a larger one.')
    if o.sheet and U:
        n=min(len(U),60);c=6;s=Image.new('RGB',(c*250,((n-1)//c+1)*220),'#1b1b1b');d=ImageDraw.Draw(s)
        for i,r in enumerate(U[:n]):
            t=r['_t'];t.thumbnail((242,188));s.paste(t,(i%c*250+4,i//c*220+24));d.text((i%c*250+4,i//c*220+6),f"{i+1} {safe(os.path.basename(r['file']))[:26]} {r['origin']}".encode('latin-1','replace').decode('latin-1'),fill='#ffd24a' if r['why'] else '#fff')
        s.save(o.sheet,quality=86);print('\nSheet:',o.sheet,'(first',n,'photos)')
    if o.out:json.dump([{k:v for k,v in r.items() if k[0]!='_'} for r in rows],open(o.out,'w',encoding='utf8'),ensure_ascii=False,indent=1)
if __name__=='__main__':main()
