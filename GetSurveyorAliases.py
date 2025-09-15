import requests
import json
import socket
import re
import csv
import sys
import argparse

# Create the parser
parser = argparse.ArgumentParser(description="A simple example script.")

parser.add_argument("--flow_name", type = int, default = 0, help = "If flow names output as desired use --flow_name=1")
parser.add_argument("--suppress_aliases", type = int, default = 0, help = "If supressing aliases output as desired use --suppress_aliases=1")
parser.add_argument("--input_srcs", type = int, default = 0, help = "If supressing aliases output as desired use --input_srcs=1")

args = parser.parse_args()

probe_list = []
unique_srcs = []
probe_dict = {}
timeoutval = 5
num_programs = 0
sources = []
answer = []
SHID_temp = ["27674", "10458", "00060", "00386"]
DROPPED_list = []
counter = 0                                                                                     #
decommed_dropped = []                                                                           #

host = [
    # '100.85.119.117',
    # '24.175.142.4',                   # POST-TVRO DCM - DRHMNCEV-IQ-STR-0001
    # '24.175.142.5',                   # POST-TVRO DCM - DRHMNCEV-IQ-STR-0002
    # '24.175.142.6',                   # POST-TVRO DCM - DRHMNCEV-IQ-STR-0003
    # '24.175.142.7',                   # POST-TVRO DCM - DRHMNCEV-IQ-STR-0004
    # '24.175.134.4',                   # POST-TVRO DCM - SNDGCAAX-IQ-STR-0001
    # '24.175.134.5',                   # POST-TVRO DCM - SNDGCAAX-IQ-STR-0002
    # '24.175.134.6',                   # POST-TVRO DCM - SNDGCAAX-IQ-STR-0003
    # '24.175.134.7',                   # POST-TVRO DCM - SNDGCAAX-IQ-STR-0004
# '100.85.36.109',                      # ALDLMI-TL-SURV-ANY-0001A
# # '100.85.36.110',                    # ALDLMI-TL-SURV-ANY-0001B
# # '100.85.36.111',                    # ALDLMI-TL-SURV-ANY-0002A
# # '100.85.36.112',                    # ALDLMI-TL-SURV-ANY-0002B
# '100.85.36.113',                      # ALDLMI-TL-SURV-ANY-0003A
# '100.85.36.114',                      # ALDLMI-TL-SURV-ANY-0003B
# '100.84.104.47',                      # CLHGOHCC-TL-SURV-ANY-0001A
# '100.84.104.48',                      # CLHGOHCC-TL-SURV-ANY-0001B
# '100.84.104.49',                      # CLHGOHCC-TL-SURV-ANY-0002A
# '100.84.104.50',                      # CLHGOHCC-TL-SURV-ANY-0002B
# '107.8.232.96',                         # CLMKOHPE-TL-SURV-ANY-0001A
# '107.8.232.97',                         # CLMKOHPE-TL-SURV-ANY-0001B
# '107.8.232.98',                         # CLMKOHPE-TL-SURV-ANY-0002A
# '107.8.232.99',                         # CLMKOHPE-TL-SURV-ANY-0002B
# '107.8.232.100',                        # CLMKOHPE-TL-SURV-ANY-0003A
# '107.8.232.101',                        # CLMKOHPE-TL-SURV-ANY-0003B
# '107.8.232.102',                        # CLMKOHPE-TL-SURV-ANY-0004A
# '107.8.232.103',                        # CLMKOHPE-TL-SURV-ANY-0004B
# '107.8.232.104',                        # CLMKOHPE-TL-SURV-ANY-0005A
# '107.8.232.105',                        # CLMKOHPE-TL-SURV-ANY-0005B
# '107.8.232.106',                        # CLMKOHPE-TL-SURV-ANY-0006A
# '107.8.232.107',                        # CLMKOHPE-TL-SURV-ANY-0006B
# '100.85.100.55',                      # DLLBTXLB-TL-SURV-ANY-0004A
# '100.85.100.56',                      # DLLBTXLB-TL-SURV-ANY-0004B
# '100.85.100.57',                      # DLLBTXLB-TL-SURV-ANY-0005A
# '100.85.100.58',                      # DLLBTXLB-TL-SURV-ANY-0005B
# '100.85.100.59',                      # DLLBTXLB-TL-SURV-ANY-0006A
# '100.85.100.60',                      # DLLBTXLB-TL-SURV-ANY-0006B
# '100.85.100.61',                      # DLLBTXLB-TL-SURV-ANY-0007A
# '100.85.100.62',                      # DLLBTXLB-TL-SURV-ANY-0007B
# '100.85.100.63',                      # DLLBTXLB-TL-SURV-ANY-0008A
# '100.85.100.64',                      # DLLBTXLB-TL-SURV-ANY-0008B
# '100.85.100.65',                      # DLLBTXLB-TL-SURV-ANY-0009A
# '100.85.100.66',                      # DLLBTXLB-TL-SURV-ANY-0009B
# '100.85.134.81',                      # DRHMNCEV-TL-SURV-ANY-0001A
# '100.85.134.82',                      # DRHMNCEV-TL-SURV-ANY-0001B
# '100.85.134.83',                      # DRHMNCEV-TL-SURV-ANY-0002A
# '100.85.134.84',                      # DRHMNCEV-TL-SURV-ANY-0002B
# '100.85.134.85',                      # DRHMNCEV-TL-SURV-ANY-0003A
# '100.85.134.86',                      # DRHMNCEV-TL-SURV-ANY-0003B
# '100.85.134.87',                      # DRHMNCEV-TL-SURV-ANY-0004A
# # '100.85.134.88',                        # DRHMNCEV-TL-SURV-ANY-0004B
# '100.85.134.89',                      # DRHMNCEV-TL-SURV-ANY-0005A
# '100.85.134.90',                      # DRHMNCEV-TL-SURV-ANY-0005B
# # '69.205.178.97',
# '69.205.178.98',
# '69.205.178.99',
# '69.205.178.100',
# # '69.205.178.101',
# # '69.205.178.102',
# '69.205.178.103',
# '69.205.178.104',
# '69.205.178.105',
# # '69.205.178.106',
# '69.205.178.107',
# # '69.205.178.108',
# '69.205.178.109',
# '69.205.178.110',
# '100.85.40.98',
# '100.85.40.99',
# '100.84.165.53',
# '100.84.165.55',
# '100.84.165.60',
# '100.84.165.61',
# '100.84.165.62',
# '100.84.165.63',
# '100.84.165.64',
# '100.84.165.65',
'100.84.165.58',
# '100.84.165.59',
# '100.85.127.195',
# '100.85.127.196',
# '100.85.127.197',
# '100.85.127.198',
# '100.85.121.42',
# '100.85.121.43',
# '100.85.121.44',
# '100.85.121.45',
# '100.85.94.145',
# '100.85.94.146',
# '100.85.94.147',
# '100.85.94.148',
# '100.85.94.149',
# '100.85.94.150',
# '100.85.94.151',
# '100.85.94.152',
# '100.85.94.161',
# '100.85.94.162',
# '100.85.46.224',
# '100.85.46.225',
# # # '100.85.46.212',
# # # '100.85.46.214',
# # # '100.85.46.213',
# # '100.85.46.215',
# '100.85.105.192',                 # TAMQFLPM-TL-SURV-ANY-0001A
# '100.85.105.193',                 # TAMQFLPM-TL-SURV-ANY-0001B
# '100.85.105.194',                 # TAMQFLPM-TL-SURV-ANY-0002A
# '100.85.105.195',                 # TAMQFLPM-TL-SURV-ANY-0002B
# '100.85.105.196',                 # TAMQFLPM-TL-SURV-ANY-0003A
# '100.85.105.197'                  # TAMQFLPM-TL-SURV-ANY-0003B
]

def search_dicts_by_key_value(data_list, key, value):
    return [d for d in data_list if d.get(key) == value]

for i in range(len(host)):  
    # print()
    print('DATA FROM PROBE ' + host[i])
    
    try:
        response1 = requests.get("http://" + host[i] + "/api/management/ports", timeout=timeoutval)
        response1.raise_for_status()
    except requests.exceptions.RequestException as e:
        print("DEVICE UNREACHABLE - " + host[i])
        continue
        # exit(f"Device unreachable: {e}")
    
    surveyor_port_data = json.loads(response1.text)
  
    port_count = surveyor_port_data['count']

    counter = int = 0 
    
    try: 
            response = requests.get("http://" + host[i] + "/api/management/aliases")
            response.raise_for_status()
    except requests.exceptions.RequestException as e:
            print(f"DEVICE UNREACHABLE: {e}")    
    
    surveyor_alias_data = json.loads(response.text)



    while int < surveyor_alias_data['count']:
        if args.flow_name == 1: print(surveyor_alias_data['flowAliases'][int]['name'] + "," + str(surveyor_alias_data['flowAliases'][int]['port']) + "," + surveyor_alias_data['flowAliases'][int]['srcIp'] + "," + surveyor_alias_data['flowAliases'][int]['dstIp'] + "," + str(surveyor_alias_data['flowAliases'][int]['dstPort']))
        # print(surveyor_alias_data['flowAliases'][int]['srcIp'] + "_" + surveyor_alias_data['flowAliases'][int]['dstIp'] + "_" + str(surveyor_alias_data['flowAliases'][int]['dstPort']))
        if args.input_srcs == 1:
            if surveyor_alias_data['flowAliases'][int]['srcIp'] not in unique_srcs:
                 unique_srcs.append(surveyor_alias_data['flowAliases'][int]['srcIp'])
        j = 0
        if args.suppress_aliases == 0:
            while j <  len(surveyor_alias_data['flowAliases'][int]['progAliases']):
                print(surveyor_alias_data['flowAliases'][int]['progAliases'][j]['name'] + "," + str(surveyor_alias_data['flowAliases'][int]['progAliases'][j]['progNumber']))
                j += 1
        int += 1

    if args.input_srcs == 1: print(unique_srcs)

    unique_srcs = []

    # print(surveyor_alias_data['count'])
    # print(len(surveyor_alias_data['flowAliases'][2]['progAliases']))
    # print(surveyor_alias_data['flowAliases'][2]['progAliases'])

    # while counter < port_count: 
    #     try:
    #         # response = requests.get("http://" + host[i] + "/api/v2/management/aliases?port=" + str(counter), timeout=timeoutval)       
    #         response = requests.get("http://" + host[i] + "/api/management/aliases")
    #         response.raise_for_status()
    #     except requests.exceptions.RequestException as e:
    #         # print(f"Device unreachable: {e}")    
    #         # exit(f"Device unreachable: {e}")    
    #         continue
    #     surveyor_alias_data = json.loads(response.text)

    #     print(surveyor_alias_data['flowAliases'][87]['progAliases'])
    #     print(surveyor_alias_data['count'])
    #     exit()

    #     alias_length = len(surveyor_alias_data['aliases'][0])
    #     print('NUMBER OF SERVICES ON PORT ' + str(counter) + ' -> ' + str(alias_length))
        # count = 0
        # while count < alias_length:
        # # while count < 2:    
        #     try:
        #          source = surveyor_alias_data['aliases'][count]['encapsulation'][0]['src']

        #          if source not in sources:
        #             sources.append(source)
        #          while num_programs < len(surveyor_alias_data['aliases'][count]['programs']):
        #             # print(surveyor_alias_data['aliases'][count]['programs'][num_programs]['name'] + "," + host[i] + "," + source)
        #             print(surveyor_alias_data['aliases'][count]['programs'])
        #             service_name = surveyor_alias_data['aliases'][count]['name']
        #             port_numb = surveyor_alias_data['aliases'][count]['port']
        #             probe_ip = host[i]
        #             SDT_name = surveyor_alias_data['aliases'][count]['programs'][num_programs]['name']

        #             # probe_dict = {
        #             #     "shid":service_name[-5:],
        #             #     "name":service_name,
        #             #     "port":port_numb,
        #             #     "probe":probe_ip,
        #             #     "SDT_name":SDT_name
        #             # }

        #             probe_dict = {
        #                 "shid":service_name[-4:],
        #                 "probe":probe_ip,
        #                 "name":service_name,
        #                 "port":port_numb
        #             }

        #             print(probe_dict)
        #             print ("\n")
        #             probe_list.append(probe_dict)
                    
        #             num_programs += 1
        #     except KeyError:
        #         print("KEY NOT FOUND")
        #     count += 1
        #     num_programs = 0
        # counter += 1    
    # answer.append(search_dicts_by_key_value(probe_list, 'shid', '00386'))

# print("PROBE LIST")
# print(probe_list)

# url = "https://dev-safehouse.vo.charter.com/api/v4/safehouse/services.json?api_key=AccessDevelopmentAPI"

# # Send GET request
# response = requests.get(url, verify=False)

# print(response)
# # Check if the request was successful
# if response.status_code == 200:
#     # Access the HTML content
#     html_content = response.json()
 
#     while counter < len(html_content['data']):
#         # if ('Dropped' in html_content['data'][counter]['service_name'] or 'decommissioned' in html_content['data'][counter]['service_name'] or 'DECOM' in html_content['data'][counter]['service_name']):
#         # if re.search('drop', html_content['data'][counter]['service_name'], re.IGNORECASE):
#         # #    decommed_dropped.append(str(f"{html_content['data'][counter]['service_id']:05d}") + "," + html_content['data'][counter]['service_name'])
#         #     decommed_dropped.append(str(f"{html_content['data'][counter]['service_id']:05d}"))
#         # elif re.search('DECOM', html_content['data'][counter]['service_name'], re.IGNORECASE):
#         #     decommed_dropped.append(str(f"{html_content['data'][counter]['service_id']:05d}"))
#         counter += 1
# else:
#     print(f"Failed to retrieve data. Status code: {response.status_code}")
#     print("Using static csv file for services decommissioned/dropped data\n")
#     with open('c:\\Users\\P3220514\\OneDrive - Charter Communications\\Desktop\\python\\decom_drop.csv', 'r', encoding='utf-8-sig') as file:
#         csv_reader = csv.reader(file)
#         for row in csv_reader:
#             # print(str(row))
#             decommed_dropped.append(str(row[0]).zfill(5))
#             # exit()

# # decommed_dropped.remove('Service ID')

# print("COMPARING MASTER ALIAS LIST WITH DECOMMISSIONED AND DROPPED SERVICE LIST \n")
# for item in decommed_dropped:
#     # print(item)
#     return_val = search_dicts_by_key_value(probe_list, 'shid', item)
#     if not return_val:
#         continue
#     else:
#         answer.append(return_val)

# # print("ANSWER")

# print(answer)