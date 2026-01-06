from flask import Flask, render_template
from pyecharts import options as opts
from pyecharts.charts import Bar, Pie
import pymysql

app = Flask(__name__)

def get_data_from_db():
    conn = pymysql.connect(host='localhost', user='root', password='123456', database='library_db')
    cursor = conn.cursor()
    # 获取评分分布
    cursor.execute("SELECT rating, COUNT(*) FROM books GROUP BY rating")
    rating_data = cursor.fetchall()
    # 获取分类分布
    cursor.execute("SELECT category, COUNT(*) FROM books GROUP BY category")
    category_data = cursor.fetchall()
    conn.close()
    return rating_data, category_data

@app.route('/')
def index():
    # 准备数据
    rating_data, category_data = get_data_from_db()

    # 制作评分分布柱状图
    rating_x = [f"{item[0]} Star" for item in rating_data]
    rating_y = [item[1] for item in rating_data]
    bar_chart = (
        Bar()
        .add_xaxis(rating_x)
        .add_yaxis("书籍数量", rating_y)
        .set_global_opts(title_opts=opts.TitleOpts(title="书籍评分分布图"))
    )

    # 制作分类分布饼图
    category_names = [item[0] for item in category_data]
    category_counts = [item[1] for item in category_data]
    pie_chart = (
        Pie()
        .add(
            series_name="书籍分类",
            data_pair=list(zip(category_names, category_counts)),
            radius=["30%", "60%"],
            label_opts=opts.LabelOpts(
                formatter="{b}: {d}%",
                position="outside",
                distance=20,
            ),
            label_line_opts=opts.PieLabelLineOpts(
                length=15,
                smooth=True,
            ),
        )
        .set_global_opts(
            title_opts=opts.TitleOpts(title="书籍分类分布图"),
            legend_opts=opts.LegendOpts(
                pos_left="center",
                pos_top="5%",
                orient="horizontal",
                type_="scroll",
            ),
        )
        .set_series_opts(
            tooltip_opts=opts.TooltipOpts(
                trigger="item",
                formatter="{a} <br/>{b}: {c} ({d}%)",
            ),
        )
    )

    # 渲染图表代码到模板
    bar_code = bar_chart.render_embed()
    pie_code = pie_chart.render_embed()
    return render_template('index.html', bar_code=bar_code, pie_code=pie_code)

if __name__ == '__main__':
    app.run(debug=True)