from openai import OpenAI
from config import OPENROUTER_API_KEY

client = OpenAI(base_url='https://openrouter.ai/api/v1', api_key=OPENROUTER_API_KEY)

def summarize_text(text: str) -> str:
    # 分块摘要
    chunk_size = 3000
    chunks = [text[i:i+chunk_size] for i in range(0, len(text), chunk_size)]
    summaries = []
    for chunk in chunks:
        res = client.chat.completions.create(
            model='deepseek/deepseek-r1-0528:free',
            messages=[
                {'role':'system','content':'你是文章总结助手'},
                {'role':'user','content':f'摘要出文章解决的问题是什么、主要内容是什么，'
                                         f'应用范围场景、未来展望即可，每篇公众号不超过500个中文字符：\n{chunk}'},
                {'role':'assistant','content':'把总结的文章整理成统一的格式，按照：解决问题、主要内容、应用范围、未来展望'}
            ],
            max_tokens=500,
            temperature=0.5
        )
        summaries.append(res.choices[0].message.content.strip())
    return '\n'.join(summaries)