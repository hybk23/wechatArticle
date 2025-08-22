import time
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
from bs4 import BeautifulSoup

# 在模块初始化时创建带重试的 session
session = requests.Session()
retries = Retry(
    total=3,
    backoff_factor=1,
    status_forcelist=[429, 500, 502, 503, 504],
    allowed_methods=["GET"]
)
session.mount("https://", HTTPAdapter(max_retries=retries))

def fetch_article(url: str) -> tuple[str, str, str]:
    headers = {
        'User-Agent': (
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64) '
            'AppleWebKit/537.36 (KHTML, like Gecko) '
            'Chrome/114.0.0.0 Safari/537.36'
        ),
        'Referer': 'https://mp.weixin.qq.com/'
    }
    try:
        # 5s 连接超时，30s 读超时
        resp = session.get(url, headers=headers, timeout=(5, 30))
        resp.raise_for_status()
        text_html = resp.text
        if '该内容被投诉' in text_html or '访问过于频繁' in text_html:
            raise RuntimeError('被微信拦截')
    except requests.exceptions.ReadTimeout:
        # 最后一次重试再报错就抛出
        raise
    # 解析
    soup = BeautifulSoup(text_html, 'lxml')
    content = soup.select_one('div.rich_media_content')
    text = content.get_text(separator='\n') if content else ''
    # 公众号名
    nickname = soup.select_one('#js_name, .profile_nickname')
    account_name = nickname.get_text(strip=True) if nickname else '未知公众号'
    # 标题
    title_tag = soup.select_one('#activity-name')
    title = title_tag.get_text(strip=True) if title_tag else '未知标题'
    return text, account_name, title


if __name__ == '__main__':
    fetch_article('https://mp.weixin.qq.com/s/33LZhKUrRU9LWA8OW7C2zA')