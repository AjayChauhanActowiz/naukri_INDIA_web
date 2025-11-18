import pandas as pd
from lxml import html
import json
import ast

def join_list_if_not_na(value):
    # Case 1: If value is "N/A" → return N/A
    if value == "N/A" or pd.isna(value):
        return "N/A"

    # Case 2: Try parsing string list → actual list
    try:
        parsed = ast.literal_eval(value) if isinstance(value, str) else value
    except:
        return "N/A"

    # Case 3: If it's a list → join
    if isinstance(parsed, list):
        return " | ".join(parsed)

    return "N/A"
def html_content(html_text):
    tree = html.fromstring(html_text)
    return ''.join(tree.xpath('//text()')).strip()
df01 = pd.read_excel('naukri_sample_data_older.xlsx',keep_default_na=False)
df_list_of_dict = df01.to_dict(orient='records')
total_data = []
for df_data in df_list_of_dict:
    df_data['job_id'] = str(df_data['job_id'])
    df_data['company_id'] = str(df_data['company_id'])
    df_data['description'] = html_content(df_data['description']) if df_data['description'] != 'N/A' else 'N/A'
    df_data['about_company'] = html_content(df_data['about_company']) if df_data['about_company'] != 'N/A' else 'N/A'
    df_data['preferred_skills'] = join_list_if_not_na(df_data['preferred_skills'])
    df_data['other_skills'] = join_list_if_not_na(df_data['other_skills'])
    total_data.append(df_data)

df = pd.DataFrame(total_data)
df.fillna("N/A", inplace=True)
# Export to Excel
file_name = 'naukri_sample_data'
df.to_excel(f"{file_name}.xlsx", index=False,engine='openpyxl')
print(f"✅ Data exported to '{file_name}.xlsx' (excluding _id and path).")

