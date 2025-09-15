####################################################################################################################################################################################################### 
# Program postgresql.py 
# 
# Author: Rich Higgins - RLH Professional Services, Inc./InfinityTech, LLc 
# Created: 07/2025
# 
# 
# Stub program which takes as input a csv data file containing Safehouse ID's of servivces which have been listed as "Decommissioned" or "Dropped" (but may still be provisioned in the market
# vDCM's) but MUST NOT be provisioned in the market probes.  This program compares the decommissioned/dropped Safehouse ID's with a dump of ID's provisioned in the associated vDCM as listed in
# output from PostgreSQL query and identifes ID's that are not to be provisioned in the associated probe(s).
# 
#######################################################################################################################################################################################################

import psycopg2
import csv
import requests                                                                                 #
import json                                                                                     #
import re
import argparse

# Create the parser
parser = argparse.ArgumentParser(description="A simple example script.")
parser.add_argument("--header_list", type = int, default = 0, help = "To get header information only use --header_list==1")

args = parser.parse_args()

DROPPED_list = []
counter = 0                                                                                     #
decommed_dropped = []                                                                           #
service_list = []
master_service_list = []
html_content = {}

# # LIST OF VDCM IP'S AND ASSOCIATED PROBE NAMES
vDCM_mgmt_IP = [
#               vDCM(NE3k) mgmt IP                  Associated probe name           probe IP
#                 # '100.84.104.28',              # ALDLMI-TL-SURV-ANY-0001A
#                 # '100.84.104.30',              # ALDLMI-TL-SURV-ANY-0001A
#                 # '100.84.104.29',              # ALDLMI-TL-SURV-ANY-0001B
#                 # '100.84.104.31',              # ALDLMI-TL-SURV-ANY-0001b
#                 # '100.84.104.32',              # ALDLMI-TL-SURV-ANY-0002A
#                 # '100.84.104.34',              # ALDLMI-TL-SURV-ANY-0002A
#                 # '100.84.104.33',              # ALDLMI-TL-SURV-ANY-0002B
#                 # '100.84.104.35',              # ALDLMI-TL-SURV-ANY-0002B
                #   '100.85.36.66',                 # ALDLMI-TL-SURV-ANY-0003A        100.85.36.113
                # '100.85.36.67',                 # ALDLMI-TL-SURV-ANY-0003B        100.85.36.114
                # '100.85.36.68',                 # ALDLMI-TL-SURV-ANY-0003A        100.85.36.113
                # '100.85.36.69',                 # ALDLMI-TL-SURV-ANY-0003B        100.85.36.114
                # '100.84.104.28',                # CLHGOHCC-TL-SURV-ANY-0001A
                # '100.84.104.30',                # CLHGOHCC-TL-SURV-ANY-0001A
                # '100.84.104.29',                # CLHGOHCC-TL-SURV-ANY-0001B
                # '100.84.104.31',                # CLHGOHCC-TL-SURV-ANY-0001B
                # '100.84.104.32',                # CLHGOHCC-TL-SURV-ANY-0002A
                # '100.84.104.34',                # CLHGOHCC-TL-SURV-ANY-0002A
                # '100.84.104.33',                # CLHGOHCC-TL-SURV-ANY-0002B
                # '100.84.104.35',                # CLHGOHCC-TL-SURV-ANY-0002B
                # '107.8.232.40',                 # CLMKOHPE-TL-SURV-ANY-0001A  -   107.8.232.96
                # '107.8.232.42',                 # CLMKOHPE-TL-SURV-ANY-0001A  -   107.8.232.96
                # '107.8.232.44',                 # CLMKOHPE-TL-SURV-ANY-0001A  -   107.8.232.96
                # '107.8.232.46',                 # CLMKOHPE-TL-SURV-ANY-0001A  -   107.8.232.96
                # '107.8.232.41',                 # CLMKOHPE-TL-SURV-ANY-0001B  -   107.8.232.97
                # '107.8.232.43',                 # CLMKOHPE-TL-SURV-ANY-0001B  -   107.8.232.97
                # '107.8.232.45',                 # CLMKOHPE-TL-SURV-ANY-0001B  -   107.8.232.97
                # '107.8.232.47',                 # CLMKOHPE-TL-SURV-ANY-0001B  -   107.8.232.97
                # '107.8.232.72',                 # CLMKOHPE-TL-SURV-ANY-0002A  -   107.8.232.98
                # '107.8.232.74',                 # CLMKOHPE-TL-SURV-ANY-0002A  -   107.8.232.98
                # '107.8.232.73',                 # CLMKOHPE-TL-SURV-ANY-0002B  -   107.8.232.99
                # '107.8.232.75',                 # CLMKOHPE-TL-SURV-ANY-0002B  -   107.8.232.99
                # '107.8.232.5',                  # CLMKOHPE-TL-SURV-ANY-0003A      107.8.232.100
                # '107.8.232.8',                  # CLMKOHPE-TL-SURV-ANY-0003A      107.8.232.100
                                                # CLMKOHPE-TL-SURV-ANY-0003B    -   107.8.232.101
                                                # CLMKOHPE-TL-SURV-ANY-0004A    -   107.8.232.102
                                                # CLMKOHPE-TL-SURV-ANY-0004B    -   107.8.232.103
                # '107.8.232.11',                 # CLMKOHPE-TL-SURV-ANY-0005A      107.8.232.104
                # '107.8.232.14',                 # CLMKOHPE-TL-SURV-ANY-0005A      107.8.232.104
                # '107.8.232.19',                 # CLMKOHPE-TL-SURV-ANY-0005A      107.8.232.104
                # '107.8.232.20',                 # CLMKOHPE-TL-SURV-ANY-0005A      107.8.232.104
                                                # CLMKOHPE-TL-SURV-ANY-0005B    -   107.8.232.105
                                                # CLMKOHPE-TL-SURV-ANY-0006A    -   107.8.232.106
                                                # CLMKOHPE-TL-SURV-ANY-0006B    -   107.8.232.107
                # '24.174.45.50',                 # DLLBTXLB-TL-SURV-ANY-0004A      107.8.232.102
                # '24.174.45.52',                 # DLLBTXLB-TL-SURV-ANY-0004B  -   107.8.232.103
                # '24.174.45.54',                 # DLLBTXLB-TL-SURV-ANY-0005A  -   107.8.232.104
                # '24.174.45.56',                 # DLLBTXLB-TL-SURV-ANY-0005B  -   107.8.232.105
                # '24.174.45.58',                 # DLLBTXLB-TL-SURV-ANY-0006A
                # '24.174.45.60',                 # DLLBTXLB-TL-SURV-ANY-0006B
                # '100.85.100.18',                # DLLBTXLB-TL-SURV-ANY-0007A
                # '100.85.100.20',                # DLLBTXLB-TL-SURV-ANY-0007A
                # '100.85.100.19',                # DLLBTXLB-TL-SURV-ANY-0007B
                # '100.85.100.21',                # DLLBTXLB-TL-SURV-ANY-0007B
                # '100.85.100.22',                # DLLBTXLB-TL-SURV-ANY-0008A
                # '100.85.100.24',                # DLLBTXLB-TL-SURV-ANY-0008A
                # '100.85.100.23',                # DLLBTXLB-TL-SURV-ANY-0008B
                # '100.85.100.25',                # DLLBTXLB-TL-SURV-ANY-0008B
                # '100.85.100.26',                # DLLBTXLB-TL-SURV-ANY-0009A
                # '100.85.100.28',                # DLLBTXLB-TL-SURV-ANY-0009A
                # '100.85.100.27',                # DLLBTXLB-TL-SURV-ANY-0009B
                # '100.85.100.29',                # DLLBTXLB-TL-SURV-ANY-0009B
                # '100.85.134.46',                # DRHMNCEV-TL-SURV-ANY-0001A
                # '100.85.134.48',                # DRHMNCEV-TL-SURV-ANY-0001A
                # '100.85.134.47',                # DRHMNCEV-TL-SURV-ANY-0001B
                # '100.85.134.49',                # DRHMNCEV-TL-SURV-ANY-0001B
                # '100.85.134.50',                # DRHMNCEV-TL-SURV-ANY-0002A
                # '100.85.134.52',                # DRHMNCEV-TL-SURV-ANY-0002A
                # '100.85.134.51',                # DRHMNCEV-TL-SURV-ANY-0002B
                # '100.85.134.53',                # DRHMNCEV-TL-SURV-ANY-0002B
                # '100.85.134.42',                # DRHMNCEV-TL-SURV-ANY-0003A
                # '100.85.134.44',                # DRHMNCEV-TL-SURV-ANY-0003A
                # '100.85.134.43',                # DRHMNCEV-TL-SURV-ANY-0003B
                # '100.85.134.45',                # DRHMNCEV-TL-SURV-ANY-0003B
                # '100.85.134.58',                # DRHMNCEV-TL-SURV-ANY-0004A
                # '100.85.134.60',                # DRHMNCEV-TL-SURV-ANY-0004A
                # '100.85.134.59',                # DRHMNCEV-TL-SURV-ANY-0004B
                # '100.85.134.61',                # DRHMNCEV-TL-SURV-ANY-0004B
                # '100.85.134.54',                # DRHMNCEV-TL-SURV-ANY-0005A
                # '100.85.134.56',                # DRHMNCEV-TL-SURV-ANY-0005A
                # '100.85.134.55',                # DRHMNCEV-TL-SURV-ANY-0005B
                # '100.85.134.57',                # DRHMNCEV-TL-SURV-ANY-0005B
                # '69.205.178.4',                 # ESYRNYAW-TL-SURV-ANY-0001A
                # '69.205.178.8',                 # ESYRNYAW-TL-SURV-ANY-0001A
                # '69.205.178.12',                # ESYRNYAW-TL-SURV-ANY-0001A
                # '69.205.178.6',                 # ESYRNYAW-TL-SURV-ANY-0001B
                # '69.205.178.10',                # ESYRNYAW-TL-SURV-ANY-0001B
                # '69.205.178.14',                # ESYRNYAW-TL-SURV-ANY-0001B
                # '69.205.178.54',                # ESYRNYAW-TL-SURV-ANY-0002A
                # '69.205.178.56',                # ESYRNYAW-TL-SURV-ANY-0002A
                # '100.84.165.66',                # ESYRNYAW-TL-SURV-ANY-0002A
                # '100.84.165.68',                # ESYRNYAW-TL-SURV-ANY-0002A
                # '69.205.178.55',                # ESYRNYAW-TL-SURV-ANY-0002B
                # '69.205.178.57',                # ESYRNYAW-TL-SURV-ANY-0002B
                # '100.84.165.67',                # ESYRNYAW-TL-SURV-ANY-0002B
                # '100.84.165.69',                # ESYRNYAW-TL-SURV-ANY-0002B
                # '69.205.178.58',                # ESYRNYAW-TL-SURV-ANY-0003A
                # '69.205.178.62',                # ESYRNYAW-TL-SURV-ANY-0003A
                # '69.205.178.64',                # ESYRNYAW-TL-SURV-ANY-0003A
                # '69.205.178.59',                # ESYRNYAW-TL-SURV-ANY-0003B
                # '69.205.178.63',                # ESYRNYAW-TL-SURV-ANY-0003B
                # '69.205.178.65',                # ESYRNYAW-TL-SURV-ANY-0003B
                # '69.205.178.66',                # ESYRNYAW-TL-SURV-ANY-0004A
                # '69.205.178.68',                # ESYRNYAW-TL-SURV-ANY-0004A
                # '69.205.178.60',                # ESYRNYAW-TL-SURV-ANY-0004A
                # '69.205.178.67',                # ESYRNYAW-TL-SURV-ANY-0004B
                # '69.205.178.69',                # ESYRNYAW-TL-SURV-ANY-0004B
                # '69.205.178.61',                # ESYRNYAW-TL-SURV-ANY-0004B
                # '69.205.178.70',                # ESYRNYAW-TL-SURV-ANY-0005A
                # '69.205.178.72',                # ESYRNYAW-TL-SURV-ANY-0005A
                # '69.205.178.71',                # ESYRNYAW-TL-SURV-ANY-0005B
                # '69.205.178.73',                # ESYRNYAW-TL-SURV-ANY-0005B
                # '69.205.178.78',                # ESYRNYAW-TL-SURV-ANY-0006A
                # '69.205.178.80',                # ESYRNYAW-TL-SURV-ANY-0006A
                # '69.205.178.79',                # ESYRNYAW-TL-SURV-ANY-0006B
                # '69.205.178.81',                # ESYRNYAW-TL-SURV-ANY-0006B
                # '69.205.178.74',                # ESYRNYAW-TL-SURV-ANY-0007A
                # '69.205.178.76',                # ESYRNYAW-TL-SURV-ANY-0007A
                # '69.205.178.75',                # ESYRNYAW-TL-SURV-ANY-0007B
                # '69.205.178.77',                # ESYRNYAW-TL-SURV-ANY-0007B
                # '100.85.40.54',                 # EUCLWI-TL-SURV-ANY-0001A
                # '100.85.40.56',                 # EUCLWI-TL-SURV-ANY-0001A
                # '100.85.40.55',                 # EUCLWI-TL-SURV-ANY-0001B
                # '100.85.40.57',                 # EUCLWI-TL-SURV-ANY-0001B
                # '100.84.165.14',                # NYMANYFO-TL-SENT-DPI-0001A
                '100.84.165.15',                
                # '100.84.165.16',                # NYMANYFO-TL-SENT-DPI-0002A
                '100.84.165.17',                
                # '100.84.165.18',                # NYMANYFO-TL-SENT-DPI-0003A
                '100.84.165.19',                
                # '100.84.165.20',                # NYMANYFO-TL-SENT-DPI-0001A
                '100.84.165.21',                
                # '100.84.165.22',                # NYMANYFO-TL-SENT-DPI-0002A
                # '100.84.165.24',                # NYMANYFO-TL-SENT-DPI-0002A
                # '100.84.165.26',                # NYMANYFO-TL-SENT-DPI-0002A
                # '100.84.165.28',                # NYMANYFO-TL-SENT-DPI-0002A
                # '100.84.165.4',                 # NYMANYFO-TL-SURV-AGG-0001A
                # '100.84.165.6',                 # NYMANYFO-TL-SURV-AGG-0001A
                # '100.84.165.8',                 # NYMANYFO-TL-SURV-AGG-0001A
                # '100.84.165.10',                # NYMANYFO-TL-SURV-AGG-0001A
                # '100.84.165.12',                # NYMANYFO-TL-SURV-AGG-0001A
                # '100.84.165.5',                 # NYMANYFO-TL-SURV-AGG-0001B
                # '100.84.165.7',,                 # NYMANYFO-TL-SURV-AGG-0001B
                # '100.84.165.9'                 # NYMANYFO-TL-SURV-AGG-0001B
                # '100.84.165.11',                # NYMANYFO-TL-SURV-AGG-0001B
                # '100.84.165.13',                # NYMANYFO-TL-SURV-AGG-0001B
                # '100.84.165.30',                # NYMANYFO-TL-SURV-ANY-0001A
                # '100.84.165.32',                # NYMANYFO-TL-SURV-ANY-0001A
                # '100.84.165.34',                 # NYMANYFO-TL-SURV-ANY-0001A
                # '100.84.165.31',               # NYMANYFO-TL-SURV-ANY-0001B
                # '100.84.165.33',                # NYMANYFO-TL-SURV-ANY-0001B
                # '100.84.165.35',                # NYMANYFO-TL-SURV-ANY-0001B
                # '100.84.165.36',                # NYMANYFO-TL-SURV-ANY-0002A
                # '100.84.165.38',                # NYMANYFO-TL-SURV-ANY-0002A
                # '100.84.165.40',                # NYMANYFO-TL-SURV-ANY-0002A
                # '100.84.165.37',                # NYMANYFO-TL-SURV-ANY-0002B
                # '100.84.165.39',                # NYMANYFO-TL-SURV-ANY-0002B
                # '100.84.165.41',                # NYMANYFO-TL-SURV-ANY-0002B
                # '100.84.165.44',                # NYMANYFO-TL-SURV-ANY-0003A
                # '100.84.165.46',                # NYMANYFO-TL-SURV-ANY-0003A
                # '100.84.165.42',                # NYMANYFO-TL-SURV-ANY-0003A
                # '100.84.165.45',                # NYMANYFO-TL-SURV-ANY-0003B
                # '100.84.165.47',                # NYMANYFO-TL-SURV-ANY-0003B
                # '100.84.165.43',                # NYMANYFO-TL-SURV-ANY-0003B
                # '100.84.165.15',,                # NYMANYFO-TL-SURV-DPI-0001B
                # '100.84.165.17'                # NYMANYFO-TL-SURV-DPI-0001B
                # '100.84.165.19',                # NYMANYFO-TL-SURV-DPI-0001B
                # '100.84.165.21',                # NYMANYFO-TL-SURV-DPI-0001B
                # '100.84.165.23',                # NYMANYFO-TL-SURV-DPI-0002B
                # '100.84.165.25',                # NYMANYFO-TL-SURV-DPI-0002B
                # '100.84.165.27',                # NYMANYFO-TL-SURV-DPI-0002B
                # '100.84.165.29',                # NYMANYFO-TL-SURV-DPI-0002B
                # '100.85.127.158',               # OLVEMO-TL-SURV-ANY-0001A
                # '100.85.127.160',               # OLVEMO-TL-SURV-ANY-0001A
                # '100.85.127.159',               # OLVEMO-TL-SURV-ANY-0001B
                # '100.85.127.161',               # OLVEMO-TL-SURV-ANY-0001B
                # '100.85.127.162',               # OLVEMO-TL-SURV-ANY-0002A
                # '100.85.127.164',               # OLVEMO-TL-SURV-ANY-0002A
                # '100.85.127.163',               # OLVEMO-TL-SURV-ANY-0002B
                # '100.85.127.165',               # OLVEMO-TL-SURV-ANY-0002B
                # '100.85.120.82',                # SGHLGA-TL-SURV-ANY-0001A
                # '100.85.120.84',                # SGHLGA-TL-SURV-ANY-0001A
                # '100.85.120.83',                # SGHLGA-TL-SURV-ANY-0001B
                # '100.85.120.85',                # SGHLGA-TL-SURV-ANY-0001B
                # '100.85.120.86',                # SGHLGA-TL-SURV-ANY-0002A
                # '100.85.120.88',                # SGHLGA-TL-SURV-ANY-0002A
                # '100.85.120.87',                # SGHLGA-TL-SURV-ANY-0002B
                # '100.85.120.89',                # SGHLGA-TL-SURV-ANY-0002B
                # '100.85.94.90',                 # SNDGCAAX-TL-SURV-ANY-0001A
                # '100.85.94.92',                 # SNDGCAAX-TL-SURV-ANY-0001A
                # '100.85.94.94',                 # SNDGCAAX-TL-SURV-ANY-0001A
                # '100.85.94.96',                 # SNDGCAAX-TL-SURV-ANY-0001A
                # '100.85.94.98',                 # SNDGCAAX-TL-SURV-ANY-0001A
                # '100.85.94.91',                 # SNDGCAAX-TL-SURV-ANY-0001B
                # '100.85.94.93',                 # SNDGCAAX-TL-SURV-ANY-0001B
                # '100.85.94.95',                 # SNDGCAAX-TL-SURV-ANY-0001B
                # '100.85.94.97',                 # SNDGCAAX-TL-SURV-ANY-0001B
                # '100.85.94.99',                 # SNDGCAAX-TL-SURV-ANY-0001B
                # '100.85.94.100',                # SNDGCAAX-TL-SURV-ANY-0002A
                # '100.85.94.102',                # SNDGCAAX-TL-SURV-ANY-0002A
                # '100.85.94.104',                # SNDGCAAX-TL-SURV-ANY-0002A
                # '100.85.94.106',                # SNDGCAAX-TL-SURV-ANY-0002A
                # '100.85.94.108',                # SNDGCAAX-TL-SURV-ANY-0002A
                # '100.85.94.101',                # SNDGCAAX-TL-SURV-ANY-0002B
                # '100.85.94.103',                # SNDGCAAX-TL-SURV-ANY-0002B
                # '100.85.94.105',                # SNDGCAAX-TL-SURV-ANY-0002B
                # '100.85.94.107',                # SNDGCAAX-TL-SURV-ANY-0002B
                # '100.85.94.109',                # SNDGCAAX-TL-SURV-ANY-0002B
                # '100.85.94.120',                # SNDGCAAX-TL-SURV-ANY-0003A
                # '100.85.94.122',                # SNDGCAAX-TL-SURV-ANY-0003A
                # '100.85.94.121',                 # SNDGCAAX-TL-SURV-ANY-0003B
                # '100.85.94.123',               # SNDGCAAX-TL-SURV-ANY-0003B
                # '100.85.94.124',                # SNDGCAAX-TL-SURV-ANY-0004A
                # '100.85.94.126',                # SNDGCAAX-TL-SURV-ANY-0004A
                # '100.85.94.125',              # SNDGCAAX-TL-SURV-ANY-0004B
                # '100.85.94.127',                  # SNDGCAAX-TL-SURV-ANY-0004B
                # '100.85.94.110',                # SNDGCAAX-TL-SURV-ANY-0009A
                # '100.85.94.112',                # SNDGCAAX-TL-SURV-ANY-0009A
                # '100.85.94.114',                # SNDGCAAX-TL-SURV-ANY-0009A
                # '100.85.94.116',                # SNDGCAAX-TL-SURV-ANY-0009A
                # '100.85.94.118',                # SNDGCAAX-TL-SURV-ANY-0009A
                # '100.85.94.111',                # SNDGCAAX-TL-SURV-ANY-0009B
                # '100.85.94.113',                # SNDGCAAX-TL-SURV-ANY-0009B
                # '100.85.94.115',                # SNDGCAAX-TL-SURV-ANY-0009B
                # '100.85.94.117',                # SNDGCAAX-TL-SURV-ANY-0009B
                # '100.85.94.119',                # SNDGCAAX-TL-SURV-ANY-0009B
                # '100.85.46.208',                # SNLOCA-TL-SURV-ANY-0001A
                # '100.85.46.210',                # SNLOCA-TL-SURV-ANY-0001A
                # '100.85.46.209',                # SNLOCA-TL-SURV-ANY-0001B
                # '100.85.46.211',                # SNLOCA-TL-SURV-ANY-0001B
                # '100.85.46.212',                  # SNLOCA-TL-SURV-ANY-0002A
                # '100.85.46.214',              # SNLOCA-TL-SURV-ANY-0002A
                # '100.85.46.213',                # SNLOCA-TL-SURV-ANY-0002B
                # '100.85.46.215',                # SNLOCA-TL-SURV-ANY-0002B
                # '100.85.105.168',               # TAMQFLPM-TL-SURV-ANY-0001A
                # '100.85.105.164',               # TAMQFLPM-TL-SURV-ANY-0001A
                # '100.85.105.166',               # TAMQFLPM-TL-SURV-ANY-0001A
                # '100.85.105.169',               # TAMQFLPM-TL-SURV-ANY-0001B
                # '100.85.105.165',              # TAMQFLPM-TL-SURV-ANY-0001B
                # '100.85.105.167',                # TAMQFLPM-TL-SURV-ANY-0001B
                # '100.85.105.170',               # TAMQFLPM-TL-SURV-ANY-0002A
                # '100.85.105.172',               # TAMQFLPM-TL-SURV-ANY-0002A
                # '100.85.105.174',               # TAMQFLPM-TL-SURV-ANY-0002A
                # '100.85.105.171',               # TAMQFLPM-TL-SURV-ANY-0002B
                # '100.85.105.173',               # TAMQFLPM-TL-SURV-ANY-0002B
                # '100.85.105.175',               # TAMQFLPM-TL-SURV-ANY-0002B
                # '100.85.105.176',               # TAMQFLPM-TL-SURV-ANY-0003A
                # '100.85.105.178',               # TAMQFLPM-TL-SURV-ANY-0003A
                # '100.85.105.177',               # TAMQFLPM-TL-SURV-ANY-0003B
                # '100.85.105.179'                # TAMQFLPM-TL-SURV-ANY-0003B
]

# # get decommissioned/dropped services from Safehoue_DROPPED.csv
# with open(r'C:\Users\P3220514\OneDrive - Charter Communications\Desktop\Safehouse_DROPPED.csv','r') as csvfile:
#     reader = csv.reader(csvfile)
#     for row in reader:
#         DROPPED_list = row

# url = "http://dev-conops.vo.charter.com/api/v4/safehouse/services.json?api_key=AccessDevelopmentAPI"
url = "http://dev-safehouse.vo.charter.com/api/v4/safehouse/devices.json?api_key=AccessDevelopmentAPI"

# Send GET request
# response = requests.get(url, verify=False)

# print(response)

# Check if the request was successful
# if response.status_code == 200:
#     html_content = response.json()
#     print(html_content['data'][1]['interfaces']['address']['address_type'])    

 
#     while counter < len(html_content['data']):
#         # if ('Dropped' in html_content['data'][counter]['service_name'] or 'decommissioned' in html_content['data'][counter]['service_name'] or 'DECOM' in html_content['data'][counter]['service_name']):
#         if re.search('drop', html_content['data'][counter]['service_name'], re.IGNORECASE):
#         #    decommed_dropped.append(str(f"{html_content['data'][counter]['service_id']:05d}") + "," + html_content['data'][counter]['service_name'])
#             decommed_dropped.append(str(f"{html_content['data'][counter]['service_id']:05d}"))
#         elif re.search('DECOM', html_content['data'][counter]['service_name'], re.IGNORECASE):
#             decommed_dropped.append(str(f"{html_content['data'][counter]['service_id']:05d}"))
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
# # print(decommed_dropped[0])
# # exit()

# # Connect to PostgreSQL database and retreive services provisioned on vDCM


try:
    connection = psycopg2.connect(
        database="digitalplaybookdb",
        user="charter",
        password="V1d30Ops",
        host="98.8.170.151",                        # database host
        port="5432"                                 # default PostgreSQL port
    )
    cursor = connection.cursor()

    for vDCM in vDCM_mgmt_IP:
        # Execute SQL query
        query = "SELECT data FROM eb_device_data LEFT OUTER JOIN eb_devices on device_id = eb_device_data.dd_deviceid, " \
        "jsonb_array_elements(dd_json->'device_data'->'Mux Data') as data WHERE device_modelid = 26 and device_ip='" + vDCM + "' and dd_json is not null;"
        
        cursor.execute(query)

        # Fetch all rows for the query_result
        query_result = cursor.fetchall()

        print(vDCM)
        # master_service_list.append(vDCM)
        # master_service_list.append(service_list)
        for row in query_result:
            if args.header_list == 1:
                print(row[0])
                exit()
            # print(row[0]['Output Service Name'])
            if("232." not in row[0]['Input Mcast IP']):                                                                                          # remove multicast 232 from input as those belong to LDAI/Reach and should NOT be monitored
                print(row[0]['Output Service Name'] + "," + row[0]['Output Source IP'] + "_" + row[0]['Output Mcast IP'])
                service_list.append(row[0]['Output Service Name'])
            # exit()
            # SHID = row[0]['Output Service Name'][11:16]
            # egress = row[0]['Output Source IP']
            # if SHID in decommed_dropped:
            #     print(vDCM + ", " + SHID + ", DROPPED, Egress IP = " + egress + ", " + row[0]['Output Service Name'])
            # else:
            #     continue
    print(service_list)
    # 
    # zip(*master_service_list)
    # with open('vDCM_Servivces.csv', 'w') as myfile:
    #     wr = csv.writer(myfile)
    #     for word in master_service_list:
    #             wr.writerow([word])


except psycopg2.Error as e:
    print(f"Error: {e}")
finally:
    # Close the connection
    if cursor:
        cursor.close()
    if connection:
        connection.close()