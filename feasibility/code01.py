from curl_cffi import requests
import pydash as _

cookies = {
    # 'test': 'naukri.com',
    # '_t_us': '691BFC92',
    # '_t_s': 'direct',
    # '_t_r': '1030%2F%2F',
    # 'persona': 'default',
    # '_t_ds': 'b97740c1763441810-13b97740c-0b97740c',
    # 'J': '0',
    # '_ga': 'GA1.1.1734645480.1763441811',
    # 'ak_bmsc': 'E3E593D5F5B56F8A647642B81E110797~000000000000000000000000000000~YAAQrQ7EF32mj12aAQAAoKBSlR1nkXycHx0E2m4WlEQ8Hijd+hOxLqID3VvGasBZqJyRJgxc94+w7wBkmc5F3G+wTt4WBgFSAr+/B+AzqPsokSksYj/mnAtDMqlMUrYmsL7hy8+uoOra0L1QVM+pwaBUb9CNB1wjt/1fDraEkrYgUDKpORLF9Pxg4GkEYyNvMi3mQw8GrEpCF8z9N1raPV82YTrBte0gpEgzf63/uXmYFyfUF05LginV0tJWF6WQZo0veTgV2J6sgIdaOS9PJvfilwD33gx6TBXfTHRYgCiONMHtgiGUKsf9k7cP+ed4rOM38Y9SviXQvrJIwjTU7Mjd1G5sAG2HIA3aKkBxzrF6GBFNvJXxCKsL4VKhlMwMISdK/agXzXc7FtCZMvhTtybYD4p42iLiZ9OLXW4LQpH5c9qqPJkQTt0+Nk1qrB2k4WJevLydP/YaQF8GUCs=',
    # 'g_state': '{"i_l":0,"i_ll":1763441811911,"i_b":"b+DP9U1S4POmQGEExRyCE3ShobH5ra61GHLs61oVjeM"}',
    # '_gcl_au': '1.1.353923775.1763441812',
    # 'PHPSESSID': 'i85gq32an9jvvn9vcscq07d1ap',
    # 'nauk_at': 'eyJraWQiOiIzIiwidHlwIjoiSldUIiwiYWxnIjoiUlM1MTIifQ.eyJ1ZF9yZXNJZCI6MzE4MDk2ODc0LCJzdWIiOiIzMjkxNTI2MTgiLCJ1ZF91c2VybmFtZSI6ImFqYXljaGF1aGFuLmFjdG93aXpAZ21haWwuY29tIiwidWRfaXNFbWFpbCI6dHJ1ZSwiaXNzIjoiSW5mb0VkZ2UgSW5kaWEgUHZ0LiBMdGQuIiwidXNlckFnZW50IjoiTW96aWxsYS81LjAgKFdpbmRvd3MgTlQgMTAuMDsgV2luNjQ7IHg2NCkgQXBwbGVXZWJLaXQvNTM3LjM2IChLSFRNTCwgbGlrZSBHZWNrbykgQ2hyb21lLzE0Mi4wLjAuMCBTYWZhcmkvNTM3LjM2IiwiaXBBZHJlc3MiOiI0NS4xMTQuNjUuMTMxIiwidWRfaXNUZWNoT3BzTG9naW4iOmZhbHNlLCJ1c2VySWQiOjMyOTE1MjYxOCwic3ViVXNlclR5cGUiOiJqb2JzZWVrZXIiLCJ1c2VyU3RhdGUiOiJBVVRIRU5USUNBVEVEIiwidWRfaXNQYWlkQ2xpZW50IjpmYWxzZSwidWRfZW1haWxWZXJpZmllZCI6ZmFsc2UsInVzZXJUeXBlIjoiam9ic2Vla2VyIiwic2Vzc2lvblN0YXRUaW1lIjoiMjAyNS0xMS0xOFQxMDoyNzoyMiIsInVkX2VtYWlsIjoiYWpheWNoYXVoYW4uYWN0b3dpekBnbWFpbC5jb20iLCJ1c2VyUm9sZSI6InVzZXIiLCJleHAiOjE3NjM0NDU0NDIsInRva2VuVHlwZSI6ImFjY2Vzc1Rva2VuIiwiaWF0IjoxNzYzNDQxODQyLCJqdGkiOiI2ZjkwY2Q0ZGM0MTY0YWNjYTc2NGQ2MmU1Y2U2NjQzNSIsInBvZElkIjoicHJvZC04ZmZjYjlkN2QtZ2t2c2wifQ.Kk2v_c2991XnwCRX3TeK-44vmACi-0BqnIsa4Bf69w5RF-i0KT6NjYjcYbfmTmwgt0j57hzWhka7iGwcHMexrl8e0e7ZHd3_67WT33w4D-61dav9j93tsZDiMTqrui1yQcUbT39nJlAH9AUq6fhodD2B2vFVjT4YKdLGs5EOhINlaZSEHYi_20glILLqBvEzo5_yKgN75H2WvzNQxfkB0ibzahSg9Exx2UxBwWLtnWEvMo29N8l4XtvHFQY1-aPFhSNT6rd8qeOym5oMcZoFSz29-jrX_6J85tt6bLK7U0F9MyWp_oGkHF2SMbSJVAzlNFo3QYYKnIM_eC_5G1hqiA',
    'nauk_rt': '6f90cd4dc4164acca764d62e5ce66435',
    'is_login': '1',
    'nauk_sid': '6f90cd4dc4164acca764d62e5ce66435',
    'nauk_otl': '6f90cd4dc4164acca764d62e5ce66435',
    'NKWAP': 'd28c64bc5fce42efe5150e3b54dcc9aa28e1f972dacc57ff888f4605665a7480f6d3be2404a118f292d2d6ac5f21f68f~d28c64bc5fce42efe5150e3b54dcc9aa28e1f972dacc57ff888f4605665a7480f6d3be2404a118f292d2d6ac5f21f68f~1~0',
    'MYNAUKRI[UNID]': 'f0965d9a1a9c49b39b111b9b13a2ba11',
    '_ga_T749QGK6MQ': 'GS2.1.s1763441811$o1$g1$t1763441842$j29$l0$h0',
    'nauk_ps': 'default',
    'PS': 'd28c64bc5fce42efe5150e3b54dcc9aa28e1f972dacc57ff888f4605665a7480f6d3be2404a118f292d2d6ac5f21f68f',
    '__gads': 'ID=9fae1899fb32d8bf:T=1763442143:RT=1763442143:S=ALNI_MYQezP1DFIOoF5NIKpjuyxCpuhOhQ',
    '__gpi': 'UID=000011b82c577814:T=1763442143:RT=1763442143:S=ALNI_Mbl8PnnvKNSblte2WMRoTjbiFx7nA',
    '__eoi': 'ID=6440b2274b25c13a:T=1763442143:RT=1763442143:S=AA-AfjYSlwMVRW3D9eKaeeao3U6I',
    'HOWTORT': 'ul=1763442596900&r=https%3A%2F%2Fwww.naukri.com%2Fmnjuser%2Fhomepage&hd=1763442597037',
    '_ga_K2YBNZVRLL': 'GS2.1.s1763441811$o1$g1$t1763442597$j14$l0$h0',
    'bm_sv': '5D0144BCEDE697159E11646CDA6E56D3~YAAQrQ7EF9wukF2aAQAA055elR2nvx+6K8N+62zBSG/Rv0EnLEwWZpjKJ0tf0se52CjcVUa9afeC4ZApo039DjRsFwZ2EahKGemW6OZ7iHMvHBK0dLxefyKVnX18ZikWChBapZ1Nkehdb9XBCyp8mABmD/EU1iZFE/jWHDdbUkbeJBBGRiqWpWTehuSTrOZXTMZP5chIAzWtAirr3GwAb8EpxlLh9tHkhXd2kNiJLW8LHRk+A7D3Pyz/bej/6duRuQ==~1',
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
    # 'nkparam': 'B8fl7G6ylszQ7zSMT3TsHxrEg1IqFr889+fY50L2ToJiw2vSDdzN+Ne4klCJplTDuXXVytAQPzGGQkEPJjugqw==',
    'priority': 'u=1, i',
    # 'referer': 'https://www.naukri.com/civil-engineer-jobs?k=civil%20engineer&nignbevent_src=jobsearchDeskGNB',
    'sec-ch-ua': '"Chromium";v="142", "Google Chrome";v="142", "Not_A Brand";v="99"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'empty',
    'sec-fetch-mode': 'cors',
    'sec-fetch-site': 'same-origin',
    'systemid': 'Naukri',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36',
    # 'cookie': 'test=naukri.com; _t_us=691BFC92; _t_s=direct; _t_r=1030%2F%2F; persona=default; _t_ds=b97740c1763441810-13b97740c-0b97740c; J=0; _ga=GA1.1.1734645480.1763441811; ak_bmsc=E3E593D5F5B56F8A647642B81E110797~000000000000000000000000000000~YAAQrQ7EF32mj12aAQAAoKBSlR1nkXycHx0E2m4WlEQ8Hijd+hOxLqID3VvGasBZqJyRJgxc94+w7wBkmc5F3G+wTt4WBgFSAr+/B+AzqPsokSksYj/mnAtDMqlMUrYmsL7hy8+uoOra0L1QVM+pwaBUb9CNB1wjt/1fDraEkrYgUDKpORLF9Pxg4GkEYyNvMi3mQw8GrEpCF8z9N1raPV82YTrBte0gpEgzf63/uXmYFyfUF05LginV0tJWF6WQZo0veTgV2J6sgIdaOS9PJvfilwD33gx6TBXfTHRYgCiONMHtgiGUKsf9k7cP+ed4rOM38Y9SviXQvrJIwjTU7Mjd1G5sAG2HIA3aKkBxzrF6GBFNvJXxCKsL4VKhlMwMISdK/agXzXc7FtCZMvhTtybYD4p42iLiZ9OLXW4LQpH5c9qqPJkQTt0+Nk1qrB2k4WJevLydP/YaQF8GUCs=; g_state={"i_l":0,"i_ll":1763441811911,"i_b":"b+DP9U1S4POmQGEExRyCE3ShobH5ra61GHLs61oVjeM"}; _gcl_au=1.1.353923775.1763441812; PHPSESSID=i85gq32an9jvvn9vcscq07d1ap; nauk_at=eyJraWQiOiIzIiwidHlwIjoiSldUIiwiYWxnIjoiUlM1MTIifQ.eyJ1ZF9yZXNJZCI6MzE4MDk2ODc0LCJzdWIiOiIzMjkxNTI2MTgiLCJ1ZF91c2VybmFtZSI6ImFqYXljaGF1aGFuLmFjdG93aXpAZ21haWwuY29tIiwidWRfaXNFbWFpbCI6dHJ1ZSwiaXNzIjoiSW5mb0VkZ2UgSW5kaWEgUHZ0LiBMdGQuIiwidXNlckFnZW50IjoiTW96aWxsYS81LjAgKFdpbmRvd3MgTlQgMTAuMDsgV2luNjQ7IHg2NCkgQXBwbGVXZWJLaXQvNTM3LjM2IChLSFRNTCwgbGlrZSBHZWNrbykgQ2hyb21lLzE0Mi4wLjAuMCBTYWZhcmkvNTM3LjM2IiwiaXBBZHJlc3MiOiI0NS4xMTQuNjUuMTMxIiwidWRfaXNUZWNoT3BzTG9naW4iOmZhbHNlLCJ1c2VySWQiOjMyOTE1MjYxOCwic3ViVXNlclR5cGUiOiJqb2JzZWVrZXIiLCJ1c2VyU3RhdGUiOiJBVVRIRU5USUNBVEVEIiwidWRfaXNQYWlkQ2xpZW50IjpmYWxzZSwidWRfZW1haWxWZXJpZmllZCI6ZmFsc2UsInVzZXJUeXBlIjoiam9ic2Vla2VyIiwic2Vzc2lvblN0YXRUaW1lIjoiMjAyNS0xMS0xOFQxMDoyNzoyMiIsInVkX2VtYWlsIjoiYWpheWNoYXVoYW4uYWN0b3dpekBnbWFpbC5jb20iLCJ1c2VyUm9sZSI6InVzZXIiLCJleHAiOjE3NjM0NDU0NDIsInRva2VuVHlwZSI6ImFjY2Vzc1Rva2VuIiwiaWF0IjoxNzYzNDQxODQyLCJqdGkiOiI2ZjkwY2Q0ZGM0MTY0YWNjYTc2NGQ2MmU1Y2U2NjQzNSIsInBvZElkIjoicHJvZC04ZmZjYjlkN2QtZ2t2c2wifQ.Kk2v_c2991XnwCRX3TeK-44vmACi-0BqnIsa4Bf69w5RF-i0KT6NjYjcYbfmTmwgt0j57hzWhka7iGwcHMexrl8e0e7ZHd3_67WT33w4D-61dav9j93tsZDiMTqrui1yQcUbT39nJlAH9AUq6fhodD2B2vFVjT4YKdLGs5EOhINlaZSEHYi_20glILLqBvEzo5_yKgN75H2WvzNQxfkB0ibzahSg9Exx2UxBwWLtnWEvMo29N8l4XtvHFQY1-aPFhSNT6rd8qeOym5oMcZoFSz29-jrX_6J85tt6bLK7U0F9MyWp_oGkHF2SMbSJVAzlNFo3QYYKnIM_eC_5G1hqiA; nauk_rt=6f90cd4dc4164acca764d62e5ce66435; is_login=1; nauk_sid=6f90cd4dc4164acca764d62e5ce66435; nauk_otl=6f90cd4dc4164acca764d62e5ce66435; NKWAP=d28c64bc5fce42efe5150e3b54dcc9aa28e1f972dacc57ff888f4605665a7480f6d3be2404a118f292d2d6ac5f21f68f~d28c64bc5fce42efe5150e3b54dcc9aa28e1f972dacc57ff888f4605665a7480f6d3be2404a118f292d2d6ac5f21f68f~1~0; MYNAUKRI[UNID]=f0965d9a1a9c49b39b111b9b13a2ba11; _ga_T749QGK6MQ=GS2.1.s1763441811$o1$g1$t1763441842$j29$l0$h0; nauk_ps=default; PS=d28c64bc5fce42efe5150e3b54dcc9aa28e1f972dacc57ff888f4605665a7480f6d3be2404a118f292d2d6ac5f21f68f; __gads=ID=9fae1899fb32d8bf:T=1763442143:RT=1763442143:S=ALNI_MYQezP1DFIOoF5NIKpjuyxCpuhOhQ; __gpi=UID=000011b82c577814:T=1763442143:RT=1763442143:S=ALNI_Mbl8PnnvKNSblte2WMRoTjbiFx7nA; __eoi=ID=6440b2274b25c13a:T=1763442143:RT=1763442143:S=AA-AfjYSlwMVRW3D9eKaeeao3U6I; HOWTORT=ul=1763442596900&r=https%3A%2F%2Fwww.naukri.com%2Fmnjuser%2Fhomepage&hd=1763442597037; _ga_K2YBNZVRLL=GS2.1.s1763441811$o1$g1$t1763442597$j14$l0$h0; bm_sv=5D0144BCEDE697159E11646CDA6E56D3~YAAQrQ7EF9wukF2aAQAA055elR2nvx+6K8N+62zBSG/Rv0EnLEwWZpjKJ0tf0se52CjcVUa9afeC4ZApo039DjRsFwZ2EahKGemW6OZ7iHMvHBK0dLxefyKVnX18ZikWChBapZ1Nkehdb9XBCyp8mABmD/EU1iZFE/jWHDdbUkbeJBBGRiqWpWTehuSTrOZXTMZP5chIAzWtAirr3GwAb8EpxlLh9tHkhXd2kNiJLW8LHRk+A7D3Pyz/bej/6duRuQ==~1',
}
params = {
    'noOfResults': '20',
    'urlType': 'search_by_keyword',
    'searchType': 'adv',
    # 'keyword': 'civil engineer',
    'keyword': 'architect',
    'pageNo': '1',
    # 'k': 'civil engineer',
    'nignbevent_src': 'jobsearchDeskGNB',
    # 'seoKey': 'civil-engineer-jobs',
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
# print(response.text)
# print('Neeq Architects' in response.text)
# print('Plantscosmos' in response.text)
# print('719454' in response.text)
print(fr'Neeq Architects' and '125228307' in response.text)
print(_.get(response.json(),'isLoggedIn',None))