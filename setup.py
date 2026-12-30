from setuptools import setup
setup(name='wechat-feed-reader',version='1.1.0',packages=['wechat_feed_reader'],python_requires='>=3.9',
      package_data={'wechat_feed_reader':['*.json','*.csv']},
      entry_points={'console_scripts':['wechat-feed-reader=wechat_feed_reader.runner:cli','onefeedapi-feeds=wechat_feed_reader.library:main']})
