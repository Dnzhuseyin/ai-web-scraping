#!/usr/bin/env python3
from os import environ
from time import sleep
from selenium.webdriver import Remote, ChromeOptions as Options
from selenium.webdriver.chromium.remote_connection import ChromiumRemoteConnection as Connection
from selenium.webdriver.common.by import By
from bs4 import BeautifulSoup

# SENİN BİLGİLERİN → username:password
AUTH = environ.get(
    'AUTH',
    default=''
)


def scrape_website(url):
    if not AUTH.startswith('brd-customer'):
        raise Exception("AUTH bilgisi geçerli değil!")

    print("Connecting to Browser...")
    server_addr = f"https://{AUTH}@brd.superproxy.io:9515"
    connection = Connection(server_addr, 'goog', 'chrome')
    driver = Remote(connection, options=Options())

    def cdp(cmd, params={}):
        return driver.execute('executeCdpCommand', {
            'cmd': cmd,
            'params': params,
        })['value']

    try:
        print("Connected! Starting inspect session...")
        frames = cdp("Page.getFrameTree")
        frame_id = frames['frameTree']['frame']['id']
        inspect = cdp("Page.inspect", {"frameId": frame_id})
        print("Inspect URL:", inspect['url'])

        print("Scraping in 10 seconds...")
        sleep(10)

        print(f"Navigating to {url}...")
        driver.get(url)

        sleep(2)

        print("Scraping raw HTML...")
        html_source = driver.page_source

        if html_source is None or html_source.strip() == "":
            print("HTML boş geldi!")
            return ""

        print("HTML başarıyla alındı.")
        return html_source

    except Exception as e:
        print(f"HATA: {e}")
        return ""

    finally:
        print("Closing session.")
        driver.quit()





def extract_body_content(html_content):
    soup = BeautifulSoup(html_content, 'html.parser')
    body_content = soup.body
    if body_content:
        return str(body_content)
    return ""

def clean_body_content(body_content):
    soup = BeautifulSoup(body_content, 'html.parser')

    for script_or_style in soup(['script', 'style']):
        script_or_style.extract()

    cleaned_content = soup.get_text(separator='\n')
    cleaned_content = '\n'.join(
        line.strip() for line in cleaned_content.splitlines() if line.strip()
    )

    return cleaned_content

def split_dom_content(dom_content, max_length=6000):
    return[
        dom_content[i: i + max_length] for i in range(0, len(dom_content), max_length)
    ]


