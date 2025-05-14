#初始化csv文件
import csv
def init(self):
    with open(f'{self.query}.csv', 'a', newline='', encoding='utf_8_sig') as f:
        writer = csv.writer(f)
        writer.writerow(['视频标题', '视频链接', '博主名称', '博主链接', '国家', 'telegram链接', 'whatsapp链接', 'twitter链接', 'facebook链接', 'instagram链接'])

    #爬博主信息：
    # 先解析出所有链接
    contact_url_els = self.browser.find_elements(By.XPATH, '//*[@id="link-list-container"]/a')
    for j in contact_url_els:
        url = j.get_attribute('href')
        if "t.me" in url: # 电报链接
            de_url = unquote(url)
            de_url_dict = parse_qs(urlparse(de_url).query)
            url = de_url_dict.get("q")[0]
            telegram_url = url
        if "wa.link" in url or "api.whatsapp.com" in url: # whatsapp链接
            de_url = unquote(url)
            de_url_dict = parse_qs(urlparse(de_url).query)
            url = de_url_dict.get("q")[0]
            whatsapp_url = url
        if "twitter.com" in url: # twitter链接
            de_url = unquote(url)
            de_url_dict = parse_qs(urlparse(de_url).query)
            url = de_url_dict.get("q")[0]
            twitter_url = url
        if "facebook.com" in url: # facebook链接
            de_url = unquote(url)
            de_url_dict = parse_qs(urlparse(de_url).query)
            url = de_url_dict.get("q")[0]
            facebook_url = url
        if "instagram.com" in url: # instagram链接
            de_url = unquote(url)
            de_url_dict = parse_qs(urlparse(de_url).query)
            url = de_url_dict.get("q")[0]
            instagram_url = url