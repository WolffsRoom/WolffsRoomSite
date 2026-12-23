"""The v1.1.5+ installer receives a hash-pinned, 6+1 RE4 v1.1.4 manifest."""
import hashlib,json,sys,tempfile,unittest
from pathlib import Path
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools'))
import build,store

class Re4Multipart(unittest.TestCase):
    def test_vita_catalog_and_manifest(self):
        slug='resident-evil-4-gamecube'
        posts,_=build.load_all()
        with tempfile.TemporaryDirectory() as temp,patch.object(store,'app_release',return_value=None):
            store.write_store({slug:posts[slug]},[slug],slug,build.GROUPS,temp)
            root=Path(temp)
            p=json.loads((root/'store-v115.json').read_text(encoding='utf-8'))['posts'][0]
            self.assertEqual(p['slug'],'resident-evil-4-livearea-manual')
            data=p['downloads'][1]
            self.assertEqual(data['re4_mode'],1)
            manifest=(root/data['url'].rsplit('/',1)[-1]).read_bytes()
            self.assertEqual(hashlib.sha256(manifest).hexdigest(),data['re4_sha256'])
            m=json.loads(manifest)
            self.assertEqual(m['game'],'RE4GC0001')
            parts=m['data_pak']['parts']
            self.assertEqual(len(parts),6)
            self.assertEqual(sum(x['part_bytes'] for x in parts),3050389504)
            self.assertEqual(len(m['extras']['entries']),31)
            self.assertEqual(data['tamanho'],sum(x['bytes'] for x in parts)+m['extras']['bytes'])
            self.assertTrue(all(x['bytes']<2**31 for x in parts+[m['extras']]))
            self.assertEqual(len(p['downloads']),8)
            self.assertEqual([d.get('re4_mode') for d in p['downloads'][3:]],[3,2,2,2,2])
            old=json.loads((root/'store-v105.json').read_text(encoding='utf-8'))['posts'][0]
            self.assertEqual(old['downloads'][1]['arquivo'],'Data-RE4-1.1.4.zip')
            self.assertNotIn('re4_mode',old['downloads'][1])

if __name__=='__main__':
    unittest.main()
