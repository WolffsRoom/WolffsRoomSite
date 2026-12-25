import copy
import json
import sys
import tempfile
import unittest
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
import store


class ModernVitaImages(unittest.TestCase):
    def test_separate_catalog_smaller_images_and_pixel_fidelity(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / 'store/test').mkdir(parents=True)
            pixel = Image.new('RGBA', (128, 128), (20, 40, 80, 255))
            pixel.paste((240, 160, 20, 255), (20, 20, 80, 80))
            pixel.save(root / 'store/test/pixel.png', compress_level=0)
            # A tiny optimized image may beat WebP: keep the original in that case.
            Image.new('RGB', (1, 1)).save(root / 'store/test/tiny.png', optimize=True)
            catalog = {'app': {'versao': '1.3.34'}, 'posts': [
                {'slug': 'pixel', 'pixel': True, 'capa': 'store/test/pixel.png',
                 'capturas': ['store/test/pixel.png'], 'downloads': [{'url': 'https://example.org/game.vpk'}]},
                {'slug': 'tiny', 'pixel': False, 'capa': 'store/test/tiny.png', 'capturas': []}]}
            before = copy.deepcopy(catalog)
            store.write_modern_catalog(catalog, tmp)
            self.assertEqual(catalog, before)
            modern = json.loads((root / 'store-v134.json').read_text('utf-8'))
            for old, new in zip(catalog['posts'], modern['posts']):
                self.assertLessEqual((root / new['capa']).stat().st_size, (root / old['capa']).stat().st_size)
            webp = modern['posts'][0]['capa']
            self.assertTrue(webp.endswith('.webp'))
            self.assertEqual(webp, modern['posts'][0]['capturas'][0])
            with Image.open(root / webp) as result:
                self.assertEqual(result.convert('RGBA').tobytes(), pixel.tobytes())
            self.assertEqual(modern['posts'][0]['downloads'], before['posts'][0]['downloads'])
            expected = {p['capa'] for p in modern['posts'] if p['capa'].endswith('.webp')}
            self.assertEqual(len(list(root.glob('store/test/*.webp'))), len(expected))


if __name__ == '__main__':
    unittest.main()
