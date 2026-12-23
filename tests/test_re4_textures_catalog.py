"""Current RE4 post uses the legacy app-only ID for transactional texture switching."""
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools'))
import build,store

class RE4TextureCatalog(unittest.TestCase):
    def test_v115_only_and_special_installer(self):
        slug='resident-evil-4-gamecube'
        legacy='resident-evil-4-livearea-manual'
        posts,_=build.load_all()
        post=posts[slug]
        packs=json.loads((ROOT/'tools/re4-textures.json').read_text(encoding='utf-8'))['textures']
        with tempfile.TemporaryDirectory() as out, patch.object(store,'app_release',return_value=None):
            store.write_store({slug:post},[slug],slug,build.GROUPS,out)
            for name in ['store.json','store-v1.json','store-v103.json','store-v105.json']:
                p=json.loads((Path(out)/name).read_text(encoding='utf-8'))['posts'][0]
                self.assertEqual(p['slug'],slug)
                self.assertEqual(len(p['downloads']),3)
            p=json.loads((Path(out)/'store-v115.json').read_text(encoding='utf-8'))['posts'][0]
            self.assertEqual(p['slug'],legacy)
            self.assertEqual(p['site_slug'],slug)
            self.assertTrue(p['destaque'])
            downloads=p['downloads']
            self.assertEqual(len(downloads),8)
            self.assertEqual([d['arquivo'] for d in downloads[:3]],['RE4-v1.1.4.vpk','re4-install.json','Dublagem-PTBR-RE4-1.1.4.zip'])
            self.assertEqual(downloads[1]['re4_mode'],1)
            self.assertEqual([d['re4_mode'] for d in downloads[3:]],[3,2,2,2,2])
            for idx,(entry,pack) in enumerate(zip(downloads[3:],packs)):
                self.assertEqual(entry['arquivo'],pack['filename'])
                self.assertEqual(entry['url'],pack['url'])
                self.assertEqual(entry['re4_sha256'],pack['sha256'])
                self.assertEqual(entry['tamanho'],pack['bytes'] if idx else 0)
            self.assertTrue(all('re4-textures' not in link[1] for link in p['pt']['links']))
            self.assertTrue(all('re4-textures' not in link[1] for link in p['en']['links']))

if __name__=='__main__':
    unittest.main()
