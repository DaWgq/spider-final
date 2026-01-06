-- 创建 books 表，用于存储从 books.toscrape.com 爬取的书籍数据
CREATE TABLE IF NOT EXISTS books (
    -- id: 自增主键，唯一标识每本书籍
    id INT AUTO_INCREMENT PRIMARY KEY COMMENT '书籍ID，自增主键',
    
    -- title: 书名，存储书籍的完整标题
    -- 使用 VARCHAR(255) 可满足大多数书名长度需求
    title VARCHAR(255) NOT NULL COMMENT '书名',
    
    -- price: 价格，存储书籍价格信息
    -- 使用 DECIMAL(10,2) 精确存储两位小数的金额
    price DECIMAL(10, 2) NOT NULL COMMENT '价格，单位为英镑',
    
    -- rating: 评分，存储书籍的星级评分
    -- 使用 INT 类型，取值范围为 1-5（1星到5星）
    -- 添加 CHECK 约束确保评分在有效范围内
    rating INT NOT NULL COMMENT '评分，1-5星',
    CONSTRAINT chk_rating CHECK (rating >= 1 AND rating <= 5),
    
    -- availability: 库存状态，存储书籍的库存信息
    -- 使用 VARCHAR(100) 可存储类似 "In stock (19 available)" 的文本
    availability VARCHAR(100) NOT NULL COMMENT '库存状态',
    
    -- category: 分类，存储书籍所属的分类
    -- 使用 VARCHAR(100) 可存储分类名称，如 "Science Fiction"、"Travel" 等
    category VARCHAR(100) NOT NULL COMMENT '书籍分类'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='书籍信息表，存储从 books.toscrape.com 爬取的数据';

-- 为常用查询字段创建索引，提高查询性能
CREATE INDEX idx_category ON books(category) COMMENT '分类索引，便于按分类查询';
CREATE INDEX idx_rating ON books(rating) COMMENT '评分索引，便于按评分筛选';
CREATE INDEX idx_price ON books(price) COMMENT '价格索引，便于按价格排序和筛选';