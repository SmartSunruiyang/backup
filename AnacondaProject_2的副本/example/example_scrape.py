import re
import requests
import logging
import json
from urllib.parse import *
from multiprocessing import pool

# 设置日志
logging.basicConfig(level=logging.DEBUG,
                    format='%(asctime)s - %(filename)s[line:%(lineno)d] - %(levelname)s: %(message)s')
BASE_URL = 'https://ssr1.scrape.center'
RESULT_DIR = 'results'
TOTAL_PAGE = 10


# 首页爬取
def scrape_home(url):
    try:
        response = requests.get(url)
        if response.status_code == 200:
            logging.info(f'succeed in scraping {url}')
            return response.text
        else:
            logging.error(f'status_code is {response.status_code}')
    except requests.exceptions.RequestException:
        logging.error(url, exc_info=True)
    finally:
        logging.info('scrape was finished')


# 提取url
def parse_index(url):
    pattern = re.compile('<a.*?href="(.*?)".*?class="name">')
    url = re.findall(pattern, scrape_home(url))
    logging.info('finish parsing')
    return url


# 爬详情
def scrape_detail(url):
    html = scrape_home(url)
    # 正则，就近，前后标志，不可重叠
    pattern_cover = re.compile('<div.*?class="item.*?<img.*?src="(.*?)".*?class="cover">', re.S)
    cover = re.search(pattern_cover, html)
    pattern_name = re.compile('<h2.*?class="m-b-sm">(.*?)</h2>')
    name = re.search(pattern_name, html)
    pattern_categories = re.compile('<button.*?category.*?<span>(.*?)</span>', re.S)
    categories = re.findall(pattern_categories, html)
    pattern_published_time = re.compile('(\d{4}-\d{2}-\d{2})\s.*?上映')
    published_time = re.search(pattern_published_time, html)
    pattern_drama = re.compile('<p.*?>(.*?)</p>', re.S)
    drama = re.search(pattern_drama, html)
    pattern_score = re.compile('<p.*?score.*?>(.*?)</p>', re.S)
    score = re.search(pattern_score, html)
    if published_time:
        return {
            'cover': cover.group(1),
            'name': name.group(1),
            'categories': categories,
            'published_time': published_time.group(1).strip(),
            'drama': drama.group(1).strip().replace('\n', ''),
            'score': float(score.group(1).strip())
        }
    else:
        return {
            'cover': cover.group(1),
            'name': name.group(1),
            'categories': categories,
            'drama': drama.group(1).strip().replace('\n', ''),
            'score': float(score.group(1).strip())
        }


# 保存成json
def save_mode(data):
    name = data['name']
    path = f'{RESULT_DIR}/{name}.json'
    logging.info(f'saving {name}.json......')
    # json编码，第二个参数用open写入，encoding是编码，防止乱码。ensure_acsii表示非unicode编码，让中文字正常显示，indent表示缩进
    json.dump(data, open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)


# 主程序
def main(page):
    # 拼接url
    url = urljoin(BASE_URL, f'page/{page}')
    # 这个list是一页的详情页url
    data_list = parse_index(url)
    for data in data_list:
        urls = urljoin(BASE_URL, data)
        save_mode(scrape_detail(urls))


if __name__ == '__main__':
    pool = pool.Pool()
    pages = range(1, TOTAL_PAGE + 1)
    pool.map(main, pages)
    pool.close()
    pool.join()
    logging.info('ALL FINISHED！！！')





