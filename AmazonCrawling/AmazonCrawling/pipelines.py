# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
from itemadapter import ItemAdapter

# AmazonCrawling/pipelines.py

import sqlite3

class AmazoncrawlingPipeline:

    def __init__(self):
        self.create_connection()
        self.create_table()

    def create_connection(self):
        self.conn = sqlite3.connect('amazoncrawling.db')
        self.curr = self.conn.cursor()

    def create_table(self):
        self.curr.execute('''DROP TABLE IF EXISTS amazoncrawling_tb''')
        self.curr.execute('''
            CREATE TABLE amazoncrawling_tb (
                product_name TEXT,
                product_auther TEXT,
                product_price TEXT,
                product_imagelink TEXT
            )
        ''')

    def process_item(self, item, spider):
        self.store_db(item, spider)
        return item

    def store_db(self, item, spider):
        try:
            self.curr.execute('''
                INSERT INTO amazoncrawling_tb VALUES (?, ?, ?, ?)
            ''', (
                item.get('product_name'),
                item.get('product_auther'),
                item.get('product_price'),
                item.get('product_imagelink')
            ))
            self.conn.commit()
        except Exception as e:
            spider.logger.error(f"Database insert failed: {e}")

