"""Optional R32 TeX, PDF links and page comparison. Requires Tectonic and PDF packages."""
from argparse import ArgumentParser
import os
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
import re
import sys
from subprocess import run, PIPE, STDOUT
import PIL
from PIL import Image, ImageChops, ImageOps
import pypdf
import pypdfium2 as pm
from release_text import ROOT, RELEASE, digest, require

ARTICLES = 'abc4 coefficients double erh-isigma1 goldbach-isigma1 maxwell-pa nine oddzeta schanuel-isigma1 schanuel tower'.split()


def table(aux, text, doc):
    positions = {}
    for i, line in enumerate(text.splitlines(), 1):
        for key in re.findall(r'\\label\{([^{}]+)\}',line):
            require(key not in positions,key)
            positions[key] = i
    result = {}
    for line in aux.splitlines():
        if not line.startswith(r'\newlabel{') or re.fullmatch(r'\\newlabel\{tocindent-?\d+\}\{[-.0-9]+pt\}',line):
            continue
        m = re.fullmatch(r'\\newlabel\{([^{}]+)\}\{\{(.*?)\}\{(\d+)\}\{.*\}\{([^{}]*)\}\{\}\}\s*',line)
        require(m, line)
        tag, number, page, target = m.groups()
        require(tag not in result and tag in positions,tag)
        require(target in doc.named_destinations and 0<int(page)<=len(doc.pages),target)
        result[tag] = (number, page, target, str(positions[tag]))
    require(set(positions)==set(result),'source vs auxiliary labels '+str(set(positions)^set(result))[:180])
    return result


def inspect(path):
    reader = pypdf.PdfReader(path)
    loc = reader.named_destinations
    internal = []
    urls = []
    for i,page in enumerate(reader.pages,1):
        for obj in page.get('/Annots',[]):
            annotation = obj.get_object()
            if '/A' not in annotation:
                continue
            act = annotation['/A']
            if act['/S']=='/GoTo':
                dest = act['/D']
                require(dest in loc,'missing internal link')
                require(0<=reader.get_destination_page_number(loc[dest])<len(reader.pages),'target page')
                internal.append((i,dest))
            else:
                require(act['/S']=='/URI','unrecognized PDF action')
                uri = str(act['/URI'])
                require(uri.startswith(('https://','http://')) and ' ' not in uri,'URI '+uri)
                urls.append((i,uri))
    return reader,sorted(internal),sorted(urls)


def render(doc,i):
    page = doc[i]
    bitmap = page.render(scale=1.5)
    image = bitmap.to_pil().convert('RGB')
    bitmap.close()
    page.close()
    return image


def proof(name, saved, folder, opt):
    prefix=folder/name
    prefix.with_suffix('.tex').write_bytes((RELEASE/(name+'.tex')).read_bytes())
    env = os.environ.copy()
    env['SOURCE_DATE_EPOCH']='1797490800'
    if opt.cache:
        env['TECTONIC_CACHE_DIR']=str(opt.cache.resolve())
    cmd=['tectonic','--keep-logs','--keep-intermediates']
    if opt.offline:
        cmd.append('-C')
    job = run([*cmd,name+'.tex'], cwd=folder, env=env, stdout=PIPE, stderr=STDOUT)
    require(job.returncode==0, job.stdout.decode(errors='replace')[-1000:])
    log=prefix.with_suffix('.log').read_text(errors='replace')
    for word in ('Overfull','Missing character','Undefined control sequence','There were undefined',
                 'multiply defined','unresolved references','Fatal error'):
        require(word not in log,name+' '+word)
    new=prefix.with_suffix('.pdf')
    orig=RELEASE/new.name
    old, jumps, urls = inspect(orig)
    fresh, after, url2 = inspect(new)
    require(jumps==after and urls==url2,name+' different links')
    text=prefix.with_suffix('.tex').read_text('utf8')
    aux=prefix.with_suffix('.aux').read_text('utf8')
    labels=table(aux,text,old)
    with pm.PdfDocument(orig) as d,pm.PdfDocument(new) as e:
        require(len(old.pages)==len(fresh.pages)==len(e)==len(d),name+' page count')
        pix = sha256()
        margins = []
        for i in range(len(d)):
            first = render(d,i)
            second = render(e,i)
            require(first.size==second.size and ImageChops.difference(first,second).getbbox() is None,
                    name+' rendered difference '+str(i+1))
            pix.update(first.tobytes())
            bbox = ImageOps.invert(first.convert('L')).getbbox()
            require(bbox is not None,'blank page')
            l,t,r,b=bbox
            margins.append((l,t,first.width-r,first.height-b))
            require(min(margins[-1])>=12,'close to page boundary '+str(i+1))
            if opt.gallery:
                if i%25==0:
                    grid=Image.new('RGB',(900,1175),'#d7dddf')
                grid.paste(ImageOps.contain(first,(177,232)),((i%5)*180,((i%25)//5)*235))
                if i%25==24 or i==len(d)-1:
                    grid.save(saved/(name+'-'+str(i//25)+'.png'))
        row = (name, str(len(d)), str(len(labels)), str(len(jumps)), str(len(urls)),
               ','.join(str(min(s)) for s in zip(*margins)),
               digest(text.encode()),digest(orig.read_bytes()),pix.hexdigest())
    (saved/(name+'.tsv')).write_text('article\tlabel\tprint_number\tpage\ttarget\tline\n'+
        ''.join('\t'.join((name,k,*q))+'\n' for k,q in labels.items()),encoding='utf8')
    (saved/(name+'-urls.tsv')).write_text('article\tpage\turl\n'+
        ''.join('\t'.join((name,str(i),url))+'\n' for i,url in urls),encoding='utf8')
    print('\t'.join(row),flush=True)


if __name__=='__main__':
    cli=ArgumentParser(description=__doc__)
    cli.add_argument('out', type=Path)
    cli.add_argument('names', nargs='*')
    cli.add_argument('--gallery',action='store_true')
    cli.add_argument('--cache',type=Path)
    cli.add_argument('--offline',action='store_true')
    options=cli.parse_args()
    options.out.mkdir(parents=True,exist_ok=True)
    print('Python',sys.version.split()[0],'pypdf',pypdf.__version__,'pypdfium2',pm.PYPDFIUM_INFO,
          'PDFium',pm.PDFIUM_INFO,'Pillow',PIL.__version__,flush=True)
    print('article\tpages\tlabels\tjumps\turls\tmargins\ttex\tpdf\trgb',flush=True)
    for title in (options.names or ARTICLES):
        require(title in ARTICLES,title)
        with TemporaryDirectory() as tmp:
            proof(title,options.out,Path(tmp),options)
