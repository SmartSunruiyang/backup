from multiprocessing import pool
import requests
import logging


# 爬取次数
count = 0
headers = {
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/99.0.4844.83 Safari/537.36'
}
logging.basicConfig(level=logging.DEBUG,
                    format='%(asctime)s - %(filename)s[line:%(lineno)d] - %(levelname)s: %(message)s')


# 爬虫函数
def spider(url, num):
    try:
        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            logging.info(f'succeed in scraping {url}')
    except Exception as e:
        logging.error(e)
    else:
        logging.info(f'status code : {response.status_code}, times: {num}')
        return response.status_code


if __name__ == '__main__':
    pool = pool.Pool(processes=10)  # 进程池，参数是进程数量
    for i in range(100000):  # 爬的次数
        #  非阻塞式对每一个进程调用爬虫函数
        result = pool.apply_async(spider, ('https://61it.cn', count))
        count += 1
    print('Started')
    # 阻塞主进程
    pool.close()
    # 等待子进程
    pool.join()
    print('Ended')


