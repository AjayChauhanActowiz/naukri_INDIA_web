from curl_cffi import requests
from concurrent.futures import ThreadPoolExecutor, as_completed
from DrissionPage import Chromium, ChromiumOptions
import time
import json
import pydash as _
import threading
import extract_pl
import pandas as pd
from lxml import html


def html_content(html_text):
    tree = html.fromstring(html_text)
    return ''.join(tree.xpath('//text()')).strip()
def get_port(port_pool):
    with port_pool['lock']:
        port = port_pool['ports'][port_pool['index']]
        port_pool['index'] = (port_pool['index'] + 1) % len(port_pool['ports'])
        return port
def scrape_url(url, job_id, port):
    options = ChromiumOptions()
    options.set_local_port(port)      # unique per worker
    options.headless(False)

    browser = Chromium(options)
    tab = browser.latest_tab
    try:
        api_url = f'https://www.naukri.com/jobapi/v4/job/{job_id}'
        tab.listen.start(api_url)
        tab.get(url)
        time.sleep(2)
        res = tab.listen.wait(timeout=5)
        browser.quit()
        # return res.response.body if res else None
        nkp = dict(res.request.headers).get('nkparam',None) if res else None
        print(f'nkp : {nkp}')
        return nkp
    except Exception as e:
        browser.quit()
        # return f"Error: {e}"
        return None
def extract_pdp(docu,nkparam):
    cookies = {
        'nauk_rt': '6f90cd4dc4164acca764d62e5ce66435',
        'is_login': '1',
        'nauk_sid': '6f90cd4dc4164acca764d62e5ce66435',
        'nauk_otl': '6f90cd4dc4164acca764d62e5ce66435',
        'PS': 'd28c64bc5fce42efe5150e3b54dcc9aa28e1f972dacc57ff888f4605665a7480f6d3be2404a118f292d2d6ac5f21f68f',
    }
    headers = {
        'accept': 'application/json',
        'accept-language': 'en-US,en;q=0.9,gu;q=0.8',
        'appid': '109',
        'clientid': 'd3skt0p',
        'content-type': 'application/json',
        'gid': 'LOCATION,INDUSTRY,EDUCATION,FAREA_ROLE',
        'nkparam': nkparam,
        'priority': 'u=1, i',
        'sec-ch-ua': '"Chromium";v="142", "Google Chrome";v="142", "Not_A Brand";v="99"',
        'sec-ch-ua-mobile': '?0',
        'sec-ch-ua-platform': '"Windows"',
        'sec-fetch-dest': 'empty',
        'sec-fetch-mode': 'cors',
        'sec-fetch-site': 'same-origin',
        'systemid': 'Naukri',
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36',
    }
    params = {
        'microsite': 'y',
        'brandedConsultantJd': 'true',
    }
    response = requests.get(
        f'https://www.naukri.com/jobapi/v4/job/{docu['job_id']}',
        params=params,
        cookies=cookies,
        headers=headers,
    )
    print(response.status_code)
    json_data = response.json()
    preferred_skills = [p_skill.get('label',None) for p_skill in _.get(json_data,'jobDetails.keySkills.preferred',[])]
    other_skills = [o_skill.get('label',None) for o_skill in _.get(json_data,'jobDetails.keySkills.other',[])]
    education = []
    education.extend(_.get(json_data,'jobDetails.education.ug',[]))
    education.extend(_.get(json_data,'jobDetails.education.pg',[]))
    education.extend(_.get(json_data,'jobDetails.education.ppg',[]))
    docu.update({
        'apply_count': _.get(json_data,'jobDetails.applyCount',None),
        'created_date': _.get(json_data,'jobDetails.createdDate',None),
        'experience': _.get(json_data,'jobDetails.experienceText',None),
        'education': ' | '.join(education) if education else None,
        'description': html_content(_.get(json_data,'jobDetails.description',None).replace('<br>','. ')) if _.get(json_data,'jobDetails.description',None) else None,
        'role': _.get(json_data,'jobDetails.jobRole',None),
        'industry_type': _.get(json_data,'jobDetails.industry',None),
        'department': _.get(json_data,'jobDetails.functionalArea',None),
        'employment_type': _.get(json_data,'jobDetails.employmentType',None),
        'role_category': _.get(json_data, 'jobDetails.roleCategory', None),
        'about_company': html_content(_.get(json_data,'jobDetails.companyDetail.details',None).replace('<br>','. ')) if _.get(json_data,'jobDetails.companyDetail.details',None) else None,
        'job_highlights': _.get(json_data, 'jobDetails.shortDescription', '') if len(_.get(json_data, 'jobDetails.shortDescription', ''))!=0 else None,
        'location': _.get(json_data, 'jobDetails.locations[0].label', None),
        'preferred_skills': ' | '.join(preferred_skills) if preferred_skills else None,
        'other_skills': ' | '.join(other_skills) if other_skills else None,
        'minimum_salary': _.get(json_data,'jobDetails.salaryDetail.minimumSalary',None),
        'maximum_salary': _.get(json_data,'jobDetails.salaryDetail.maximumSalary',None),
        'salary_label': _.get(json_data,'jobDetails.salaryDetail.label',None),
        'currency': _.get(json_data,'jobDetails.salaryDetail.currency',None),
        'review_count': _.get(json_data,'ambitionBoxDetails.companyInfo.ReviewsCount',None),
        'rating': _.get(json_data,'ambitionBoxDetails.companyInfo.AggregateRating',None),
    })
    print(f'{docu['company_name']} completed')
    return docu
def process_all_urls(url_list, max_workers=1):
    base_port = 9000
    ports = [base_port + i for i in range(max_workers)]
    port_pool = {'ports': ports, 'index': 0, 'lock': threading.Lock()}
    results = []

    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        futures = {}
        for data in url_list:
            port = get_port(port_pool)
            future = executor.submit(
                scrape_url,
                data['url'],
                data['job_id'],
                port
            )
            futures[future] = data

        for future in as_completed(futures):
            job = futures[future]

            try:
                result = future.result()
            except Exception as e:
                result = f"Error: {e}"
            if result and 'Error' not in result:
                results.append(extract_pdp(job,result))
                # results.append({
                #     "job_id": job["job_id"],
                #     "url": job["url"],
                #     "result": result
                # })

    return results

list_search_text = ['civil engineer','architect']
list_urls = []
# for item in result:
#     print(item["job_id"], "=>", item["result"])
for search_text in list_search_text:
    list_urls.extend(extract_pl.pl_data(search_text))
# with open('pl_urls.py','w',encoding='utf-8') as f:
#     f.write(f'list_urls = {list_urls}')
result = process_all_urls(list_urls, max_workers=1)

df = pd.DataFrame(result)
df.fillna("N/A", inplace=True)
# Export to Excel
file_name = 'naukri_sample_data02'
df.to_excel(f"{file_name}.xlsx", index=False,engine='openpyxl')
print(f"✅ Data exported to '{file_name}.xlsx' (excluding _id and path).")
