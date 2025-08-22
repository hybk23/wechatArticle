import os

# 微信验证 Token
WECHAT_TOKEN = os.environ.get('WECHAT_TOKEN', '')

# OpenRouter (LLM API Key)
OPENROUTER_API_KEY = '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'

# 邮件配置
SMTP_HOST   = 'smtp.163.com'
SMTP_PORT   = 465                 # 163 SSL 端口
SMTP_USER   = 'wruiann@163.com'   # 发件人账号
SMTP_PASS   = 'URnBtaeSdjgMhguj'         # 180天后过期
MAIL_SENDER = 'wruiann@163.com'   # 邮件“From”字段，一般和 SMTP_USER 保持一致

# 数据库
DATABASE_URL = os.environ.get('DATABASE_URL', 'sqlite:///wechat.db')