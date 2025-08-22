# app.py
from flask import Flask, request, abort
import xmltodict
from storage import save_record
import os

app = Flask(__name__)

def verify_signature(req):
    return True  # todo 实现微信服务器签名验证逻辑

@app.route('/wechat/receive', methods=['GET', 'POST'])
def wechat_receive():
    if request.method == 'GET':
        echostr = request.args.get('echostr', '')
        if verify_signature(request):
            return echostr
        return abort(403)

    xml = request.data
    try:
        data = xmltodict.parse(xml).get('xml', {})
        if data.get('MsgType') == 'link':
            from_user = data.get('FromUserName')
            msg_id = data.get('MsgId')
            msg_type = data.get('MsgType')
            url = data.get('Url')
            desc = data.get('Description')
            title = data.get('Title')
            print(f"接收到链接消息：from={from_user},title={title}, msg_id={msg_id}, url={url}")
            print("当前数据库文件路径：", os.path.abspath("wechat.db"))
            save_record(from_user, msg_id, msg_type, title, desc, url)
        else:
            print("非 link 消息，不处理")
    except Exception as e:
        print("解析或保存失败：", e)

    return ''

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001, debug=True)
