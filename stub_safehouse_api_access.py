####################################################################################################################################################################################################### 
# Program stub_safehouse_api_access.py 
# 
# Author: Rich Higgins - RLH Professional Services, Inc./InfinityTech, LLc 
# Created: 07/2025
# 
# 
# Stub program which uses the Safehouse API to produce a list of servics which have been designated as "decommissioned" or "Dropped" (but may still be provisioned in the market
# vDCM's) that MUST NOT be provisioned in the market probes. 
# 
#######################################################################################################################################################################################################

import requests
import json
import csv

counter = 0
decommed_dropped = []
# URL of the API
# url = "http://dev-conops.vo.charter.com/api/v4/safehouse/services.json?api_key=AccessDevelopmentAPI&service_name=HBO Family HD West"
url = "http://dev-conops.vo.charter.com/api/v4/safehouse/services.json?api_key=AccessDevelopmentAPI"

# Send GET request
response = requests.get(url, verify=False)

# Check if the request was successful
if response.status_code == 200:
    # Access the HTML content
    html_content = response.json()
    while counter < len(html_content['data']):
        if ('Dropped' in html_content['data'][counter]['service_name'] or 'decommissioned' in html_content['data'][counter]['service_name']):
           decommed_dropped.append(str(f"{html_content['data'][counter]['service_id']:05d}") + "," + html_content['data'][counter]['service_name'])
        counter += 1
else:
    print(f"Failed to retrieve data. Status code: {response.status_code}")
    with open('c:\\Users\\P3220514\\OneDrive - Charter Communications\\Desktop\\python\\decom_drop.csv', 'r', encoding='utf-8-sig') as file:
        csv_reader = csv.reader(file)
        for row in csv_reader:
            print(row[0])

            # print(str(f"{row[0]:05d}"))
            decommed_dropped.append(str(row[0]))

# print(decommed_dropped)
    # with open("C:\\Users\\P3220514\\Documents\\dropped.csv", mode='w', newline='') as csvfile:
    #     writer = csv.writer(csvfile)
    #     writer.writerows([decommed_dropped])