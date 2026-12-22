"""RE4 combines the old VPK asset count and measured R2 downloads."""
import sys
import unittest
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
import build,store

class Re4R2CounterTests(unittest.TestCase):
    def test_exact_historical_asset(self):
        assets=[{'name':store.RE4_LEGACY_ASSET,'download_count':1147},
                {'name':'unrelated.vpk','download_count':99999}]
        with patch.object(store,'_api',return_value={'assets':assets}):
            self.assertEqual(store.re4_legacy_count(),1147)
        with patch.object(store,'_api',return_value={'assets':[]}):
            self.assertIsNone(store.re4_legacy_count())

    def test_counter_and_home_update(self):
        posts,_=build.load_all()
        p=posts['resident-evil-4-gamecube']
        self.assertTrue(p['home_allowed'])
        self.assertEqual(p['video'],'JAR2XdcCefY')
        self.assertEqual(p['downloads'][0]['tamanho'],13397997)
        with patch.object(store,'re4_legacy_count',return_value=1147), patch.object(store,'re4_r2_count',return_value=12), patch.object(store,'upstream_release_data',return_value=None):
            store.populate_download_totals({p['slug']:p})
        self.assertEqual(p['github_downloads_total'],1159)
        for lang in ('pt','en'):
            html=build.article(p,lang)
            self.assertIn('1.159',html)
            self.assertIn('data-wr-re4-legacy="1147"',html)
            self.assertIn('GitHub + R2 (VPK)',html)
        with patch.object(store,'re4_legacy_count',return_value=1147), patch.object(store,'re4_r2_count',return_value=None), patch.object(store,'upstream_release_data',return_value=None):
            store.populate_download_totals({p['slug']:p})
        self.assertIsNone(p['github_downloads_total'])

if __name__=='__main__':
    unittest.main()
