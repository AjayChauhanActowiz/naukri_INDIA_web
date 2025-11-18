

def fun(url,job_id):
    try:
        # cookie_url = 'https://www.avis.com.au/en/home'
        from DrissionPage import Chromium, ChromiumOptions
        import time
        options = ChromiumOptions()
        options.headless(False)
        options.set_local_port(9223)
        browser = Chromium(options)
        # browser = Chromium()
        tab = browser.latest_tab
        tab.listen.start(f'https://www.naukri.com/jobapi/v4/job/{job_id}')
        tab.get(url)
        time.sleep(2)
        # tab.wait.load_start()
        # s = tab.listen.wait().request.headers
        s = tab.listen.wait(timeout=3).response.body
        return s
    except:
        return None
list_urls = [
    {'url': 'https://www.naukri.com/job-listings-civil-engineer-plantscosmos-hyderabad-1-to-2-years-171125029484', 'job_id': '171125029484'},
    {'url': 'https://www.naukri.com/job-listings-civil-engineer-prosim-research-development-bengaluru-0-to-2-years-171125017813', 'job_id': '171125017813'},
    {'url': 'https://www.naukri.com/job-listings-civil-engineer-blue-chip-technologies-engineering-p-ltd-yadadri-bhuvanagiri-0-to-4-years-171125007809', 'job_id': '171125007809'},
    {'url': 'https://www.naukri.com/job-listings-civil-engineer-us-process-novel-office-bengaluru-0-to-2-years-041125927777', 'job_id': '041125927777'}
]
# print(fun('https://www.naukri.com/job-listings-civil-engineer-plantscosmos-hyderabad-1-to-2-years-171125029484','171125029484'))
for url_data in list_urls:
    print(fun(url_data['url'],url_data['job_id']))