import requests
import scrapy
import re
import json
from json import JSONDecodeError
from urllib.parse import urlencode
from ..items import NikeItem


class ANikeSpider(scrapy.Spider):
    name = "_nike_"
    allowed_domains = ["www.nike.com.cn", "api.nike.com.cn"]

    def start_requests(self):
        base_url = "https://api.nike.com.cn/cic/browse/v2"
        params = {
            "queryid": "products",
            "anonymousId": "V8co2pESMbyjizsPLQ2uk",
            "country": "cn",
            "endpoint": "/product_feed/rollup_threads/v2?filter=marketplace(CN)&filter=language(zh-Hans)&filter=employeePrice(true)&anchor=0&consumerChannelId=d9a5bc42-4b9c-4976-858a-f159cf99c647&count=48",
            "language": "zh-Hans",
            "localizedRangeStr": "{lowestPrice} — {highestPrice}"
        }
        url = f"{base_url}?{urlencode(params)}"
        yield scrapy.Request(
            url=url,
            callback=self.parse,
        )

    def parse(self, response):
        data = json.loads(response.text)
        products = data.get('data', {}).get('products', {}).get('products', [])
        for product in products:
            colorways = product.get('colorways', [])
            for colorway in colorways:
                pdp_url = colorway.get('pdpUrl')
                if pdp_url:
                    # 补全URL（如果是不完整路径）
                    full_url = f"https://www.nike.com.cn{pdp_url.strip('{countryLang}')}"
                    print("完整产品URL:", full_url)
                    yield scrapy.Request(url=full_url, callback=self.parse_product)

    def parse_product(self, response):
        item = NikeItem()
        title = ''.join(response.xpath('//div[@id="title-container"]//text()').getall())
        price = response.xpath('//div[@id="price-container"]/span[1]/text()').get()
        color = ''.join(response.xpath('//*[@id="product-description-container"]/ul/li[1]/text()').getall()[2])
        sizes = ''.join(re.findall(r'"sizes":\[(.*?)\],"sizeSelectError"', response.text)[0])
        try:
            data = json.loads(f"[{sizes}]")
            sizes = ','.join([item["localizedLabel"] for item in data])
        except JSONDecodeError:
            print("解析失败，可能需要预处理")
        sku = ''.join(response.url.split('/')[-1])
        details = ''.join(response.xpath('//*[@id="product-description-container"]/p//text()').get())
        img_urls = ''.join(response.xpath('//*[@id="hero-image"]/div[1]/img/@src').get())

        item['title'] = title
        item['price'] = price
        item['color'] = color
        item['sizes'] = sizes
        item['sku'] = sku
        item['details'] = details
        item['img_urls'] = img_urls
        return item
