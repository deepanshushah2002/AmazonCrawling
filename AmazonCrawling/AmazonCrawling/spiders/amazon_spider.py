import scrapy
from ..items import AmazoncrawlingItem

class AmazonSpiderSpider(scrapy.Spider):
    name = "amazon"
    allowed_domains = ['amazon.in']
    start_urls = [
        "https://www.amazon.in/s?k=books&rh=p_n_publication_date%3A2684819031"
    ]

    custom_settings = {
        'ROBOTSTXT_OBEY': False,  # Amazon blocks in robots.txt
        'DOWNLOAD_DELAY': 1.0,    # Slow down to avoid getting blocked
        'DEFAULT_REQUEST_HEADERS': {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept-Language': 'en-US,en;q=0.9',
        },
    }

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
