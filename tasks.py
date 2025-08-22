from datetime import datetime
from jinja2 import Environment, FileSystemLoader

from sendmails import send_email
from storage import get_records_grouped_last_week,get_subscribers
from fetcharticle import fetch_article
from summarizer import summarize_text

# 1. 准备 Jinja2 环境
env = Environment(
    loader=FileSystemLoader('templates'),
    autoescape=True,
)

def build_weekly_report() -> str:
    """返回渲染后的 HTML 周报"""
    raw_items = get_records_grouped_last_week()

    # 抓取 & 摘要，并组织成渲染用的列表
    items = []
    for r in raw_items:
        # 获取页面
        # todo 这里account，已经在数据库里存了，是否再次重复获取要考虑一下，或者就是看哪个不为空用哪个
        text, account, title = fetch_article(r["url"])
        # llm总结
        # todo prompt要重新搞，太离谱了出来的内容
        summary = summarize_text(text)
        items.append({
            "url": r["url"],
            "account": account,
            "title": title,
            "summary": summary.replace('\n', '<br>'),
            "first_time": r["first_time"].strftime('%Y-%m-%d %H:%M'),
        })

    template = env.get_template('report.html')
    html = template.render(
        date=datetime.utcnow().strftime('%Y-%m-%d'),
        items=items
    )
    return html

def weekly_job():
    html = build_weekly_report()
    emails = [ e[0] for e in get_subscribers() ]  # 假设 get_subscribers 返回[(email,),...]
    if emails:
        send_email("【周报】本周公众号摘要", html, emails)
    else:
        print("⚠️ 没有订阅者，跳过发送")





if __name__ == "__main__":
    # weekly_job();
    # 测试报告生成
    html = build_weekly_report()
    with open('report.html', 'w', encoding='utf-8') as f:
        f.write(html)
    print("已生成 report.html，直接用浏览器打开即可预览")

    # 测试发送邮件
    # with open('report.html', 'r', encoding='utf-8') as f:
    #     html = f.read()
    # send_email("微信周报测试",html,["wangr@sdc.icbc.com.cn"])

