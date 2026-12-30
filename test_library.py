import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from xml.etree import ElementTree as ET
from wechat_feed_reader.library import compile_library

class Feeds(unittest.TestCase):
    def test_library(self):
        with TemporaryDirectory() as tmp:
            root=Path(tmp)
            a=Path('wechat_feed_reader/expected.csv')
            b=root/'other.csv'
            b.write_text(a.read_text().replace('gh_demo','gh_other'))
            dest=root/'public'
            compile_library([a,a,b],dest,'https://example.org/feeds/')
            outlines=ET.parse(dest/'subscriptions.opml').findall('body/outline')
            self.assertEqual(len(outlines),2)
            for o in outlines:
                items=ET.parse(dest/o.get('xmlUrl').split('/')[-1]).findall('channel/item')
                self.assertEqual(len(items),3)
                self.assertIn('&',items[0].findtext('title'))
            with self.assertRaises(FileExistsError):
                compile_library([a],dest,'https://example.org/')
            for invalid in ['http://a.com','https://x:y@abc.org','https://a.org/?key=3']:
                with self.assertRaises(ValueError):
                    compile_library([a],root/'bad',invalid)
            b.write_text(a.read_text().replace('mp.weixin.qq.com','other.com'))
            with self.assertRaises(ValueError):
                compile_library([b],root/'bad','https://example.org/')
