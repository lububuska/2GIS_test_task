import requests

# это как бы обертка над всеми будущими post запросами
def post(url, data=None, cookies=None):
    return requests.post(url, data=data, cookies=cookies)
