from curl_cffi import requests
import pydash as _
import json
def pl_data(search_word):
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
        'authorization': 'Bearer eyJraWQiOiIzIiwidHlwIjoiSldUIiwiYWxnIjoiUlM1MTIifQ.eyJ1ZF9yZXNJZCI6MzE4MDk2ODc0LCJzdWIiOiIzMjkxNTI2MTgiLCJ1ZF91c2VybmFtZSI6ImFqYXljaGF1aGFuLmFjdG93aXpAZ21haWwuY29tIiwidWRfaXNFbWFpbCI6dHJ1ZSwiaXNzIjoiSW5mb0VkZ2UgSW5kaWEgUHZ0LiBMdGQuIiwidXNlckFnZW50IjoiTW96aWxsYS81LjAgKFdpbmRvd3MgTlQgMTAuMDsgV2luNjQ7IHg2NCkgQXBwbGVXZWJLaXQvNTM3LjM2IChLSFRNTCwgbGlrZSBHZWNrbykgQ2hyb21lLzE0Mi4wLjAuMCBTYWZhcmkvNTM3LjM2IiwiaXBBZHJlc3MiOiI0NS4xMTQuNjUuMTMxIiwidWRfaXNUZWNoT3BzTG9naW4iOmZhbHNlLCJ1c2VySWQiOjMyOTE1MjYxOCwic3ViVXNlclR5cGUiOiJqb2JzZWVrZXIiLCJ1c2VyU3RhdGUiOiJBVVRIRU5USUNBVEVEIiwidWRfaXNQYWlkQ2xpZW50IjpmYWxzZSwidWRfZW1haWxWZXJpZmllZCI6ZmFsc2UsInVzZXJUeXBlIjoiam9ic2Vla2VyIiwic2Vzc2lvblN0YXRUaW1lIjoiMjAyNS0xMS0xOFQxMDoyNzoyMiIsInVkX2VtYWlsIjoiYWpheWNoYXVoYW4uYWN0b3dpekBnbWFpbC5jb20iLCJ1c2VyUm9sZSI6InVzZXIiLCJleHAiOjE3NjM0NDU0NDIsInRva2VuVHlwZSI6ImFjY2Vzc1Rva2VuIiwiaWF0IjoxNzYzNDQxODQyLCJqdGkiOiI2ZjkwY2Q0ZGM0MTY0YWNjYTc2NGQ2MmU1Y2U2NjQzNSIsInBvZElkIjoicHJvZC04ZmZjYjlkN2QtZ2t2c2wifQ.Kk2v_c2991XnwCRX3TeK-44vmACi-0BqnIsa4Bf69w5RF-i0KT6NjYjcYbfmTmwgt0j57hzWhka7iGwcHMexrl8e0e7ZHd3_67WT33w4D-61dav9j93tsZDiMTqrui1yQcUbT39nJlAH9AUq6fhodD2B2vFVjT4YKdLGs5EOhINlaZSEHYi_20glILLqBvEzo5_yKgN75H2WvzNQxfkB0ibzahSg9Exx2UxBwWLtnWEvMo29N8l4XtvHFQY1-aPFhSNT6rd8qeOym5oMcZoFSz29-jrX_6J85tt6bLK7U0F9MyWp_oGkHF2SMbSJVAzlNFo3QYYKnIM_eC_5G1hqiA',
        'clientid': 'd3skt0p',
        'content-type': 'application/json',
        'gid': 'LOCATION,INDUSTRY,EDUCATION,FAREA_ROLE',
        'nkparam': 'b48bxzPfHAjPpOUpz4wjfT5clCQKc7Ah8Kptj6kQTv2CLTbj723vdMByNUqxPboOT/QtB2KPMpsuAEFSedD7JA==',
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
        'noOfResults': '20',
        'urlType': 'search_by_keyword',
        'searchType': 'adv',
        'keyword': search_word,
        'pageNo': '1',
        'nignbevent_src': 'jobsearchDeskGNB',
        'src': 'jobsearchDesk',
        'latLong': '',
    }
    response = requests.get(
        'https://www.naukri.com/jobapi/v3/search',
        params=params,
        cookies=cookies,
        headers=headers,
        # impersonate='tor145'
    )
    print(response.status_code)
    job_details = _.get(response.json(),'jobDetails',[])
    return_data = []
    if not job_details:
        return return_data
    for job_detail in job_details:
        return_data.append({
            'url': 'https://www.naukri.com'+_.get(job_detail, 'jdURL', None) if _.get(job_detail, 'jdURL', None) else None,
            'company_name': _.get(job_detail, 'companyName', None),
            'job_title': _.get(job_detail,'title',None),
            'company_logo': _.get(job_detail,'logoPath',None),
            'job_id': str(_.get(job_detail,'jobId',None)) if _.get(job_detail,'jobId',None) else None,
            'job_type': _.get(job_detail,'jobType',None),
            'post': _.get(job_detail,'footerPlaceholderLabel',None),
            'company_id': str(_.get(job_detail,'companyId',None)) if _.get(job_detail,'companyId',None) else None,
            'vacancy': _.get(job_detail,'vacancy',None),
            'apply_by_time': _.get(job_detail,'applyByTime',None),
            'group_id': _.get(job_detail,'groupId',None)
        })
    if len(return_data) >=13:
        return return_data[:13]
    return return_data


