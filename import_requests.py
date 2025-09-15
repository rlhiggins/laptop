import requests
import json
import socket
import re
import csv

i = 0

url = "https://dev-safehouse.vo.charter.com/api/v4/safehouse/devices.json?vendor_model=surveyor&environment=production&api_key=AccessDevelopmentAPI"

# Send GET request
response = requests.get(url, verify=False)

surveyor_data = response.json()

number = surveyor_data['count']

while i < number:
# print("'" + surveyor_data['data'][0]['interfaces'][0]['address'] + "',     #     " + surveyor_data['data'][0]['device_name'] + "     " + surveyor_data['data'][0]['device_description'])
    if len(surveyor_data['data'][i]['interfaces'][0]['address']) > 12:
        print("'" + str(surveyor_data['data'][i]['interfaces'][0]['address']) + "',\t\t#  " + str(surveyor_data['data'][i]['device_name']) + "\t - \t" + str(surveyor_data['data'][i]['device_description']))
    else:
        print("'" + str(surveyor_data['data'][i]['interfaces'][0]['address']) + "',\t\t\t#  " + str(surveyor_data['data'][i]['device_name']) + "\t - \t" + str(surveyor_data['data'][i]['device_description']))    
    i += 1