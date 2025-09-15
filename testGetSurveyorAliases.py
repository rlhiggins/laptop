import requests
import json
import socket

probe_list = []
probe_dict = {}
timeoutval = 5
num_programs = 0
sources = []
answer = []

host = [
# # '100.85.36.109',
# # '100.85.36.110',
# # '100.85.36.111',
# # '100.85.36.112',
'100.85.36.113',
'100.85.36.114',
'100.84.104.47',
# '100.84.104.48',
'100.84.104.49',
'100.84.104.50',
'107.8.232.96',
'107.8.232.97',
'107.8.232.98',
'107.8.232.99',
'100.85.100.55',
'100.85.100.56',
'100.85.100.57',
'100.85.100.58',
'100.85.100.59',
'100.85.100.60',
'100.85.100.61',
'100.85.100.62',
'100.85.100.63',
'100.85.100.64',
'100.85.100.65',
'100.85.100.66',
'100.85.134.81',
'100.85.134.82',
'100.85.134.83',
'100.85.134.84',
'100.85.134.85',
'100.85.134.86',
'100.85.134.87',
# '100.85.134.88',
'100.85.134.89',
'100.85.134.90',
'69.205.178.97',
'69.205.178.98',
'69.205.178.99',
'69.205.178.100',
'69.205.178.101',
# '69.205.178.102',
'69.205.178.103',
'69.205.178.104',
'69.205.178.105',
# '69.205.178.106',
'69.205.178.107',
'69.205.178.108',
'69.205.178.109',
'69.205.178.110',
'100.85.40.98',
'100.85.40.99',
'100.84.165.53',
'100.84.165.55',
'100.84.165.60',
'100.84.165.61',
'100.84.165.62',
'100.84.165.63',
'100.84.165.64',
'100.84.165.65',
'100.84.165.58',
'100.84.165.59',
'100.85.127.195',
'100.85.127.196',
'100.85.127.197',
'100.85.127.198',
'100.85.121.42',
'100.85.121.43',
'100.85.121.44',
'100.85.121.45',
'100.85.94.145',
'100.85.94.146',
'100.85.94.147',
'100.85.94.148',
'100.85.94.149',
'100.85.94.150',
'100.85.94.151',
'100.85.94.152',
'100.85.94.161',
'100.85.94.162',
'100.85.46.224',
'100.85.46.225',
# # '100.85.46.212',
# # '100.85.46.214',
# # '100.85.46.213',
# '100.85.46.215',
'100.85.105.192',
'100.85.105.193',
'100.85.105.194',
'100.85.105.195',
'100.85.105.196',
'100.85.105.197'
]

def search_dicts_by_key_value(data_list, key, value):
    return [d for d in data_list if d.get(key) == value]

for i in range(len(host)):  
    print()
    print('GENERATING ALIAS LIST FROM PROBE ' + host[i])
    # print("----->>>>> " + host[i])

    try:
        response1 = requests.get("http://" + host[i] + "/api/management/ports", timeout=timeoutval)
        response1.raise_for_status()
    except requests.exceptions.RequestException as e:
        exit(f"Device unreachable: {e}")
    
    surveyor_port_data = json.loads(response1.text)
  
    port_count = surveyor_port_data['count']
    counter = 0 
    
    while counter < port_count: 
        try:
            response = requests.get("http://" + host[i] + "/api/v2/management/aliases?port=" + str(counter), timeout=timeoutval)       
            response.raise_for_status()
            surveyor_alias_data = json.loads(response.text)
        # except requests.exceptions.RequestException as e:
        #     # print(f"Device unreachable: {e}")    
        #     # exit(f"Device unreachable: {e}")    
        #     continue
        # # surveyor_alias_data = json.loads(response.text)

            alias_length = len(surveyor_alias_data['aliases'])
            print('NUMBER OF SERVICES ON PORT ' + str(counter) + ' - ' + str(alias_length))
            count = 0
            while count < alias_length:
                try:
                    source = surveyor_alias_data['aliases'][count]['encapsulation'][0]['src']
                    #  print(source)
                    if source not in sources:
                        sources.append(source)
                    while num_programs < len(surveyor_alias_data['aliases'][count]['programs']):
                        # print(surveyor_alias_data['aliases'][count]['programs'][num_programs]['name'] + "," + host[i] + "," + source)
                        service_name = surveyor_alias_data['aliases'][count]['name']
                        port_numb = surveyor_alias_data['aliases'][count]['port']
                        probe_ip = host[i]

                        probe_dict = {
                            "shid":service_name[-5:],
                            "port":port_numb,
                            "probe":probe_ip
                        }

                        # print(probe_dict)
                        # print ("\n")
                        probe_list.append(probe_dict)
                        
                        num_programs += 1
                except KeyError:
                    print("KEY NOT FOUND")
                count += 1
                num_programs = 0
        except requests.exceptions.RequestException as e:
            # print(f"Device unreachable: {e}")    
            # exit(f"Device unreachable: {e}")    
            continue
        # surveyor_alias_data = json.loads(response.text)
        counter += 1    
    answer.append(search_dicts_by_key_value(probe_list, 'shid', '00386'))

print("PROBE LIST")
print(probe_list)

print("ANSWER")
print(answer)