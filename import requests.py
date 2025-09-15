import requests
import json
import socket
import re
import csv


url = "https://dev-safehouse.vo.charter.com/api/v4/safehouse/devices.json?vendor_model=sentry&environment=production&api_key=AccessDevelopmentAPI"

# Send GET request
response = requests.get(url, verify=False)

html_content = response.json()

print(html_content['data'][0]['device_name'] + html_content['data'][0]['device_description'] + html_content['data'][0]['interfaces'][0]['address'])