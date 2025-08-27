from scrapy.cmdline import execute
# execute(['scrapy', 'crawl', '_nike_'])
execute(['scrapy', 'crawl', '_nike_','-o','nike_products.json'])