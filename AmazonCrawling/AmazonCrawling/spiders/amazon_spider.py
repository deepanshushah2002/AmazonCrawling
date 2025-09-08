import scrapy
from ..items import AmazoncrawlingItem

class AmazonSpiderSpider(scrapy.Spider):
    name = "amazon"
    allowed_domains = ['amazon.in']
    start_urls = [
        "https://www.amazon.in/s?k=books&rh=p_n_publication_date%3A2684819031"
    ]

    def parse(self, response):
        if 'text/html' not in response.headers.get('Content-Type', b'').decode():
            self.logger.warning("Non-HTML response. Skipping...")
            return

        books = response.css('div.s-main-slot > div[data-component-type="s-search-result"]')
        for book in books:
            item = AmazoncrawlingItem()
            item['product_name'] = book.css('.a-color-base.a-text-normal span::text').get()
            item['product_auther'] = book.css('.a-color-secondary .a-size-base+ .a-size-base::text').get()
            item['product_price'] = book.css('.a-price .a-price-whole::text').get()
            item['product_imagelink'] = book.css('img.s-image::attr(src)').get()
            yield item

        # Pagination
        next_page = response.css('a.s-pagination-next::attr(href)').get()
        if next_page:
            yield response.follow(next_page, callback=self.parse)
