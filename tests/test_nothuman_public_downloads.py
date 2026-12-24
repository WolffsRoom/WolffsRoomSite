import sys,unittest
from html.parser import HTMLParser
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools'))
import build

BASE='https://downloads.wolffsroom.store/v1/download/nothuman/0.20/'

class Links(HTMLParser):
    def __init__(self):super().__init__();self.anchors=[];self.buttons=[]
    def handle_starttag(self,tag,attrs):
        attrs=dict(attrs)
        if tag=='a':self.anchors.append(attrs)
        if tag=='button':self.buttons.append(attrs)

class NotHumanDownloads(unittest.TestCase):
    def test_bilingual_post_has_public_files_and_guarded_data_button(self):
        post=build.load_post('no-im-not-a-human')
        for links in [post['links'],post['en']['links']]:
            self.assertIn(BASE.replace('/0.20/','/0.20-bootfix1/')+'NoNotHuman-Vita-v0.20-ExternalData.vpk',[u for _,u in links])
            self.assertIn(BASE+'NotHuman_Data.zip',[u for _,u in links])
        parsed=Links();parsed.feed(build.detail(post))
        self.assertEqual(sum(x.get('href')==BASE.replace('/0.20/','/0.20-bootfix1/')+'NoNotHuman-Vita-v0.20-ExternalData.vpk' for x in parsed.anchors),2)
        self.assertFalse(any(x.get('href')==BASE+'NotHuman_Data.zip' for x in parsed.anchors))
        self.assertEqual(sum(x.get('data-act')=='downloadNotHumanData' for x in parsed.buttons),2)
        # Public website links must not replace the Store's coordinated beta installer.
        self.assertEqual(post['downloads'],[])

if __name__=='__main__':unittest.main()
