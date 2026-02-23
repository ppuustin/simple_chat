import os
import numpy as np
from numpy.linalg import norm

from pypdf import PdfReader
from llm_provider import EmbeddingProvider

def get_props():
    props = {}
    props['vdir'] = 'vectors'
    props['tdir'] = 'texts'
    props['ddir'] = 'docs/'
    props['vfile'] = 'vectors/{0}_{1}.npy'
    props['tfile'] =  'texts/{0}_{1}.txt'
    props['min_len'] = 15
    props['top_n'] = 5
    return props

def list_files(fdir):
    paths = [os.path.join(fdir, fn) for fn in next(os.walk(fdir))[2]]
    return paths

def ranked_items(vdir, qvec):
    cosines = {}
    for f in list_files(vdir):
        vec = np.load(f)
        cosine = np.dot(qvec, vec) / (norm(qvec) * norm(vec))
        cosines[f] = cosine

    return {k: v for k, v in sorted(cosines.items(), key=lambda item: item[1], reverse=True)}

def build_ctx(cosines, vdir, tdir, N):
    context = []
    for c in list(cosines.items())[:N]:
        print(c[0], c[1])
        ftxt = c[0].replace(vdir, tdir).replace('npy', 'txt')
        with open(ftxt,'r') as f:
            txt = f.read()
            context.append(txt)
    return context

def match(query):
    props = get_props()
    vdir, tdir = props['vdir'], props['tdir']
    N = props['top_n']
    
    fquery = 'qfile.npy'
    if os.path.isfile(fquery):
        qvec = np.load(fquery)
    else:
        client = EmbeddingProvider()
        qvec = client.get_embeddings(query)
        qvec = np.array(qvec, dtype=float)
        np.save(fquery, qvec)

    cosines = ranked_items(vdir, qvec)

    return build_ctx(cosines, vdir, tdir, N)

def index_file(client, ddir, f, vfile, tfile, min_len):
    reader = PdfReader(ddir + f)
    for index, page in enumerate(reader.pages):
        print('index:', index, ddir, f)
        text = page.extract_text()
        if len(text) > min_len:

            vec = client.get_embeddings(text)
            vec = np.array(vec, dtype=float)
            np.save(vfile.format(f, index), vec)

            with open(tfile.format(f, index), 'w') as output:
                output.write(text)

def index_files():
    props = get_props()
    vfile, tfile = props['vfile'], props['tfile']    
    ddir, min_len = props['ddir'], props['min_len']    

    client = EmbeddingProvider()

    files = os.listdir(ddir)
    for i, f in enumerate(files):
        index_file(client, ddir, f, vfile, tfile, min_len)

if __name__=="__main__":
   #index_files()
   match('What are the companys values?')
