"""Reject a stale manual or broken reader links without changing the published badge."""
import json, re
from html.parser import HTMLParser
from urllib.parse import urlsplit
from handbook import DOCS, IDS, VERSION

class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids=[]
        self.refs=[]
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if 'id' in a: self.ids.append(a['id'])
        for key in ['src','href']:
            if a.get(key): self.refs.append(urlsplit(a[key]))

def check():
    latest=json.loads((DOCS/'release.json').read_text())['version']
    history=(DOCS.parent/'releases/README.md').read_text()
    assert latest==VERSION==re.search(r'^### ([\d.]+) ',history,re.M)[1], 'Review guide and release notes for '+latest
    pages={}
    for lang in ['ar','en']:
        index=json.loads((DOCS/lang/'search.json').read_text())
        assert set(index)==set(IDS)
        for key in IDS:
            file=DOCS/lang/(key+'.html')
            tree=Links()
            tree.feed(file.read_text())
            assert len(tree.ids)==len(set(tree.ids)),file
            assert len(index[key][3])>=2 and all('step-'+str(i+1) in tree.ids for i in range(len(index[key][3]))),file
            pages[file]=tree
        home=DOCS/('en.html' if lang=='en' else 'index.html')
        tree=Links()
        tree.feed(home.read_text())
        assert all(any(ref.path==lang+'/'+k+'.html' for ref in tree.refs) for k in IDS)
        pages[home]=tree
    for file,tree in pages.items():
        for ref in tree.refs:
            if ref.scheme or ref.netloc: continue
            path=(file.parent/ref.path).resolve() if ref.path else file
            assert path.is_file(),(file,ref)
            if ref.fragment and path in pages and file.parent!=DOCS:
                assert ref.fragment in pages[path].ids,(file,ref)
    for key in IDS:
        steps=lambda l:[i for i in pages[DOCS/l/(key+'.html')].ids if i.startswith('step-')]
        assert steps('en')==steps('ar'),key
    print('Checked',len(pages),'pages, local assets, step parity and version',VERSION)
if __name__=='__main__': check()
