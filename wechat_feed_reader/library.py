"""Compile trusted local snapshots into one RSS per account plus OPML."""
import argparse
import csv
import hashlib
import re
from pathlib import Path
from urllib.parse import urlsplit
from xml.etree import ElementTree as ET
from .runner import save
from .task import COLUMNS


def compile_library(paths, folder, base):
    url = urlsplit(base)
    if (url.scheme != 'https' or not url.hostname or url.username is not None
            or url.query or url.fragment or re.search(r'[\s\\\\]', base)):
        raise ValueError('Supply a public HTTPS directory without credentials or query')
    groups = {}
    for path in paths:
        with path.open(encoding='utf-8-sig', newline='') as f:
            reader = csv.DictReader(f)
            if reader.fieldnames != COLUMNS:
                raise ValueError('Expected results.csv')
            for row in reader:
                account, link = row['source_id'], row['url']
                if (None in row or None in row.values() or
                    not re.fullmatch(r'[A-Za-z0-9_-]+', account) or
                    not re.fullmatch(r'https://mp\.weixin\.qq\.com/s(?:/[^ /?]+|\?[^ ]+)', link)):
                    raise ValueError('Invalid account or article')
                groups.setdefault(account, {})[link] = row
    if not groups:
        raise ValueError('No articles')
    index = ET.Element('opml', version='2.0')
    ET.SubElement(ET.SubElement(index, 'head'), 'title').text = 'WeChat subscriptions'
    body = ET.SubElement(index, 'body')
    files = {}
    for account, rows in sorted(groups.items()):
        name = hashlib.sha256(account.encode()).hexdigest() + '.xml'
        ET.SubElement(body, 'outline', type='rss', text=account, xmlUrl=base.rstrip('/')+'/'+name)
        feed = ET.Element('rss', version='2.0')
        channel = ET.SubElement(feed, 'channel')
        for tag, value in [('title', account), ('description','WeChat Official Account articles'), ('link', next(iter(rows)))]:
            ET.SubElement(channel, tag).text = value
        for link, row in sorted(rows.items(), key=lambda p:p[1]['published_at'], reverse=True):
            item = ET.SubElement(channel,'item')
            for tag, value in [('title',row['title'] or link),('link',link),('guid',link)]:
                ET.SubElement(item,tag).text = value
        files[name] = feed
    files['subscriptions.opml'] = index
    output = {k:ET.tostring(v, encoding='unicode') for k,v in files.items()}
    for content in output.values():
        ET.fromstring(content)
    folder.mkdir(parents=True, exist_ok=False)
    for name, content in output.items():
        save(folder/name,content)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('csv', type=Path, nargs='+')
    p.add_argument('--base',required=True)
    p.add_argument('--out',required=True,type=Path)
    args = p.parse_args()
    compile_library(args.csv,args.out,args.base)


if __name__ == '__main__':
    main()
