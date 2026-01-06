import requests
from bs4 import BeautifulSoup
import pymysql

# 1. 数据库连接配置
db_config = {
    'host': 'localhost',
    'user': 'root',
    'password': '123456',
    'database': 'library_db'
}


def save_to_db(data_list):
    conn = pymysql.connect(**db_config)
    cursor = conn.cursor()
    sql = "INSERT INTO books (title, price, rating, availability, category) VALUES (%s, %s, %s, %s, %s)"
    cursor.executemany(sql, data_list)
    conn.commit()
    conn.close()
    print(f"成功插入 {len(data_list)} 条数据")


def scrape_page(url):
    response = requests.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')
    books = soup.select('article.product_pod')
    data = []

    rating_map = {'One': 1, 'Two': 2, 'Three': 3, 'Four': 4, 'Five': 5}

    for book in books:
        title = book.h3.a['title']
        price_text = book.select_one('.price_color').text.replace('£', '')
        # 移除所有非数字和小数点的字符
        price_text = ''.join(c for c in price_text if c.isdigit() or c == '.')
        rating_class = book.select_one('.star-rating')['class'][1]
        availability = book.select_one('.instock.availability').text.strip()

        # 获取书籍详情页链接
        book_url = book.h3.a['href']
        book_url = 'http://books.toscrape.com/catalogue/' + book_url.replace('../../', '')

        # 访问详情页获取分类
        book_response = requests.get(book_url)
        book_soup = BeautifulSoup(book_response.text, 'html.parser')
        category = book_soup.select_one('ul.breadcrumb li:nth-child(3) a').text

        data.append((
            title,
            float(price_text),
            rating_map.get(rating_class, 0),
            availability,
            category
        ))
    return data


# 主程序：爬取前3页
if __name__ == '__main__':
    base_url = "http://books.toscrape.com/catalogue/page-{}.html"
    for i in range(1, 4):
        print(f"正在爬取第 {i} 页...")
        books = scrape_page(base_url.format(i))
        save_to_db(books)
print('完成')