#! /bin/python

# ###################################################################################################################################################################### 
#  program port22_check.py
#  for each IP address in the "hosts" array the program will attempt to open a port 22 socket.  If unsuccessful the host IP is added to the deadprobes list. 
#  Also, if socket.connect is unsuccessful the program will ping the host IP to determine if it is reachable on the network and add to the no_ip array on ping fail.
#
#  Author: Rich Higgins, RLH Professional Services, Inc / InfinityTech, LLc
#  Date: 6/2025
# ######################################################################################################################################################################

import smtplib
import sys
import socket
import os

port22_deadprobe_list = []
no_ping_list = []

hosts = [
'100.85.36.113',          #  ALDLMI-TL-SURV-ANY-0003A
'100.85.36.115',          #  ALDLMI-TL-SURV-ANY-0004A
'100.85.36.117',          #  ALDLMI-TL-SURV-ANY-0005A
'100.85.36.119',          #  ALDLMI-TL-SURV-ANY-0006A
'100.85.36.114',          #  ALDLMI-TL-SURV-ANY-0003B
'100.85.36.116',          #  ALDLMI-TL-SURV-ANY-0004B
'100.85.36.118',          #  ALDLMI-TL-SURV-ANY-0005B
'100.85.36.120',          #  ALDLMI-TL-SURV-ANY-0006B
'100.85.36.101',          #  ALDLMI-TL-SURV-AGG-0001A
'100.85.36.103',          #  ALDLMI-TL-SURV-AGG-0001B
'100.85.36.106',          #  ALDLMI-TL-SURV-DPI-0001B
'100.85.36.107',          #  ALDLMI-TL-SURV-DPI-0002B
'100.85.36.108',          #  ALDLMI-TL-SURV-DPI-0003B
'100.85.44.54',           #  BLNGMT93-TL-SURV-ANY-0001A
'100.85.44.56',           #  BLNGMT93-TL-SURV-ANY-0002A
'100.85.44.55',           #  BLNGMT93-TL-SURV-ANY-0001B
'100.85.44.57',           #  BLNGMT93-TL-SURV-ANY-0002B
'100.85.44.47',           #  BLNGMT93-TL-SURV-AGG-0001A
'100.85.44.49',           #  BLNGMT93-TL-SURV-AGG-0001B
'100.85.44.52',           #  BLNGMT93-TL-SURV-DPI-0001B
'100.85.44.53',           #  BLNGMT93-TL-SURV-DPI-0002B
'100.80.49.155',          #  CHRCNCTR-TL-SURV-TPT-0001
'100.80.49.156',          #  CHRCNCTR-TL-SURV-TPT-0002
'100.80.49.157',          #  CHRCNCTR-TL-SURV-TPT-0003
'100.80.49.158',          #  CHRCNCTR-TL-SURV-TPT-0004
'100.80.49.159',          #  CHRCNCTR-TL-SURV-TPT-0005
'100.85.100.49',          #  DLLBTXLB-TL-SURV-ANY-0001A
'100.85.100.51',          #  DLLBTXLB-TL-SURV-ANY-0002A
'100.85.100.53',          #  DLLBTXLB-TL-SURV-ANY-0003A
'100.85.100.55',          #  DLLBTXLB-TL-SURV-ANY-0004A
'100.85.100.57',          #  DLLBTXLB-TL-SURV-ANY-0005A
'100.85.100.59',          #  DLLBTXLB-TL-SURV-ANY-0006A
'100.85.100.63',          #  DLLBTXLB-TL-SURV-ANY-0008A
'100.85.100.65',          #  DLLBTXLB-TL-SURV-ANY-0009A
'100.85.100.50',          #  DLLBTXLB-TL-SURV-ANY-0001B
'100.85.100.52',          #  DLLBTXLB-TL-SURV-ANY-0002B
'100.85.100.54',          #  DLLBTXLB-TL-SURV-ANY-0003B
'100.85.100.56',          #  DLLBTXLB-TL-SURV-ANY-0004B
'100.85.100.58',          #  DLLBTXLB-TL-SURV-ANY-0005B
'100.85.100.60',          #  DLLBTXLB-TL-SURV-ANY-0006B
'100.85.100.61',          #  DLLBTXLB-TL-SURV-ANY-0007A
'100.85.100.62',          #  DLLBTXLB-TL-SURV-ANY-0007B
'100.85.100.64',          #  DLLBTXLB-TL-SURV-ANY-0008B
'100.85.100.66',          #  DLLBTXLB-TL-SURV-ANY-0009B
'100.85.100.41',          #  DLLBTXLB-TL-SURV-AGG-0001A
'100.85.100.43',          #  DLLBTXLB-TL-SURV-AGG-0001B
'100.85.100.45',          #  DLLBTXLB-TL-SURV-AGG-0001L
'100.85.100.46',          #  DLLBTXLB-TL-SURV-DPI-0001B
'100.85.100.47',          #  DLLBTXLB-TL-SURV-DPI-0002B
'100.85.100.48',          #  DLLBTXLB-TL-SURV-DPI-0003B
'100.84.104.47',          #  CLHGOHCC-TL-SURV-ANY-0001A
'100.84.104.49',          #  CLHGOHCC-TL-SURV-ANY-0002A
'100.84.104.48',          #  CLHGOHCC-TL-SURV-ANY-0001B
'100.84.104.50',          #  CLHGOHCC-TL-SURV-ANY-0002B
'100.84.104.42',          #  CLHGOHCC-TL-SURV-AGG-0001A
'100.84.104.43',          #  CLHGOHCC-TL-SURV-AGG-0001B
'100.84.104.41',          #  CLHGOHCC-TL-SURV-DPI-0001B
'107.8.232.96',           #  CLMKOHPE-TL-SURV-ANY-0001A
'107.8.232.98',           #  CLMKOHPE-TL-SURV-ANY-0002A
'107.8.232.100',          #  CLMKOHPE-TL-SURV-ANY-0003A
'107.8.232.102',          #  CLMKOHPE-TL-SURV-ANY-0004A
'107.8.232.104',          #  CLMKOHPE-TL-SURV-ANY-0005A
'107.8.232.106',          #  CLMKOHPE-TL-SURV-ANY-0006A
'107.8.232.97',           #  CLMKOHPE-TL-SURV-ANY-0001B
'107.8.232.99',           #  CLMKOHPE-TL-SURV-ANY-0002B
'107.8.232.101',          #  CLMKOHPE-TL-SURV-ANY-0003B
'107.8.232.103',          #  CLMKOHPE-TL-SURV-ANY-0004B
'107.8.232.105',          #  CLMKOHPE-TL-SURV-ANY-0005B
'107.8.232.107',          #  CLMKOHPE-TL-SURV-ANY-0006B
'107.8.232.88',           #  CLMKOHPE-TL-SURV-AGG-0001A
'107.8.232.90',           #  CLMKOHPE-TL-SURV-AGG-0001B
'107.8.232.92',           #  CLMKOHPE-TL-SURV-AGG-0001L
'107.8.232.93',           #  CLMKOHPE-TL-SURV-DPI-0001B
'107.8.232.94',           #  CLMKOHPE-TL-SURV-DPI-0002B
'107.8.232.95',           #  CLMKOHPE-TL-SURV-DPI-0003B
'100.85.40.98',           #  EUCLWI-TL-SURV-ANY-0001A
'100.85.40.100',          #  EUCLWI-TL-SURV-ANY-0002A
'100.85.40.102',          #  EUCLWI-TL-SURV-ANY-0003A
'100.85.40.104',          #  EUCLWI-TL-SURV-ANY-0004A
'100.85.40.106',          #  EUCLWI-TL-SURV-ANY-0005A
'100.85.40.99',           #  EUCLWI-TL-SURV-ANY-0001B
'100.85.40.101',          #  EUCLWI-TL-SURV-ANY-0002B
'100.85.40.103',          #  EUCLWI-TL-SURV-ANY-0003B
'100.85.40.105',          #  EUCLWI-TL-SURV-ANY-0004B
'100.85.40.107',          #  EUCLWI-TL-SURV-ANY-0005B
'100.85.40.90',           #  EUCLWI-TL-SURV-AGG-0001A
'100.85.40.92',           #  EUCLWI-TL-SURV-AGG-0001B
'100.85.40.95',           #  EUCLWI-TL-SURV-DPI-0001B
'100.85.40.96',           #  EUCLWI-TL-SURV-DPI-0002B
'100.85.40.97',           #  EUCLWI-TL-SURV-DPI-0003B
'100.85.119.115',          #  KNWCWA-TL-SURV-ANY-0001A
'100.85.119.117',          #  KNWCWA-TL-SURV-ANY-0002A
'100.85.119.116',          #  KNWCWA-TL-SURV-ANY-0001B
'100.85.119.118',          #  KNWCWA-TL-SURV-ANY-0002B
'100.85.119.108',          #  KNWCWA-TL-SURV-AGG-0001A
'100.85.119.110',          #  KNWCWA-TL-SURV-AGG-0001B
'100.85.119.113',          #  KNWCWA-TL-SURV-DPI-0001B
'100.85.119.114',          #  KNWCWA-TL-SURV-DPI-0002B
'66.27.253.144',           #  MILNHIXD-TL-SURV-ANY-0001A
'66.27.253.145',           #  MILNHIXD-TL-SURV-ANY-0002A
'66.27.253.149',           #  MILNHIXD-TL-SURV-AGG-0001L
'100.84.165.60',           #  NYMANYFO-TL-SURV-ANY-0001A
'100.84.165.62',           #  NYMANYFO-TL-SURV-ANY-0002A
'100.84.165.64',           #  NYMANYFO-TL-SURV-ANY-0003A
'100.84.165.61',           #  NYMANYFO-TL-SURV-ANY-0001B
'100.84.165.63',           #  NYMANYFO-TL-SURV-ANY-0002B
'100.84.165.65',           #  NYMANYFO-TL-SURV-ANY-0003B
'100.84.165.53',           #  NYMANYFO-TL-SURV-AGG-0001A
'100.84.165.55',           #  NYMANYFO-TL-SURV-AGG-0001B
'100.84.165.58',           #  NYMANYFO-TL-SURV-DPI-0001B
'100.84.165.59',           #  NYMANYFO-TL-SURV-DPI-0002B
'100.85.127.201',          #  OLOLVEMO-TL-SURV-ANY-0004A
'100.85.127.195',          #  OLVEMO-TL-SURV-ANY-0001A
'100.85.127.197',          #  OLVEMO-TL-SURV-ANY-0002A
'100.85.127.199',          #  OLVEMO-TL-SURV-ANY-0003A
'100.85.127.196',          #  OLVEMO-TL-SURV-ANY-0001B
'100.85.127.198',          #  OLVEMO-TL-SURV-ANY-0002B
'100.85.127.200',          #  OLVEMO-TL-SURV-ANY-0003B
'100.85.127.202',          #  OLVEMO-TL-SURV-ANY-0004B
'100.85.127.187',          #  OLVEMO-TL-SURV-AGG-0001A
'100.85.127.189',          #  OLVEMO-TL-SURV-AGG-0001B
'100.85.127.192',          #  OLVEMO-TL-SURV-DPI-0001B
'100.85.127.193',          #  OLVEMO-TL-SURV-DPI-0002B
'100.85.127.194',          #  OLVEMO-TL-SURV-DPI-0003B
'100.80.113.146',          #  ENWDCOCD-TL-SURV-TPT-0001
'100.80.113.147',          #  ENWDCOCD-TL-SURV-TPT-0002
'100.80.113.148',          #  ENWDCOCD-TL-SURV-TPT-0003
'100.80.113.150',          #  ENWDCOCD-TL-SURV-TPT-0005
'100.85.134.81',           #  DRHMNCEV-TL-SURV-ANY-0001A
'100.85.134.83',           #  DRHMNCEV-TL-SURV-ANY-0002A
'100.85.134.85',           #  DRHMNCEV-TL-SURV-ANY-0003A
'100.85.134.87',           #  DRHMNCEV-TL-SURV-ANY-0004A
'100.85.134.89',           #  DRHMNCEV-TL-SURV-ANY-0005A
'100.85.134.114',          #  DRHMNCEV-TL-SURV-ANY-0006A
'100.85.134.82',           #  DRHMNCEV-TL-SURV-ANY-0001B
'100.85.134.84',           #  DRHMNCEV-TL-SURV-ANY-0002B
'100.85.134.86',           #  DRHMNCEV-TL-SURV-ANY-0003B
'100.85.134.88',           #  DRHMNCEV-TL-SURV-ANY-0004B
'100.85.134.90',           #  DRHMNCEV-TL-SURV-ANY-0005B
'100.85.134.115',          #  DRHMNCEV-TL-SURV-ANY-0006B
'100.85.134.74',           #  DRHMNCEV-TL-SURV-AGG-0001A
'100.85.134.76',           #  DRHMNCEV-TL-SURV-AGG-0001B
'100.85.134.79',           #  DRHMNCEV-TL-SURV-DPI-0001B
'100.85.134.80',           #  DRHMNCEV-TL-SURV-DPI-0002B
'100.85.134.113',          #  DRHMNCEV-TL-SURV-DPI-0003B
'24.175.142.4',            #  DRHMNCEV-TL-STR-0001
'24.175.142.5',            #  DRHMNCEV-TL-STR-0002
'24.175.142.6',            #  DRHMNCEV-TL-STR-0003
'24.175.142.7',            #  DRHMNCEV-TL-STR-0004
'100.86.15.40',            #  RENONV-TL-SURV-ANY-0001A
'100.86.15.41',            #  RENONV-TL-SURV-ANY-0001B
'100.86.15.33',            #  RENONV-TL-SURV-AGG-0001A
'100.86.15.35',            #  RENONV-TL-SURV-AGG-0001B
'100.86.15.38',            #  RENONV-TL-SURV-DPI-0001B
'100.86.15.39',            #  RENONV-TL-SURV-DPI-0002B
'100.85.94.147',           #  SNDGCAAX-TL-SURV-ANY-0002A
'100.85.94.149',           #  SNDGCAAX-TL-SURV-ANY-0003A
'100.85.94.151',           #  SNDGCAAX-TL-SURV-ANY-0004A
'100.85.94.153',           #  SNDGCAAX-TL-SURV-ANY-0005A
'100.85.94.155',           #  SNDGCAAX-TL-SURV-ANY-0006A
'100.85.94.157',           #  SNDGCAAX-TL-SURV-ANY-0007A
'100.85.94.159',           #  SNDGCAAX-TL-SURV-ANY-0008A
'100.85.94.161',           #  SNDGCAAX-TL-SURV-ANY-0009A
'100.85.94.163',           #  SNDGCAAX-TL-SURV-ANY-0010A
'100.85.94.148',           #  SNDGCAAX-TL-SURV-ANY-0002B
'100.85.94.150',           #  SNDGCAAX-TL-SURV-ANY-0003B
'100.85.94.152',           #  SNDGCAAX-TL-SURV-ANY-0004B
'100.85.94.154',           #  SNDGCAAX-TL-SURV-ANY-0005B
'100.85.94.156',           #  SNDGCAAX-TL-SURV-ANY-0006B
'100.85.94.158',           #  SNDGCAAX-TL-SURV-ANY-0007B
'100.85.94.160',           #  SNDGCAAX-TL-SURV-ANY-0008B
'100.85.94.162',           #  SNDGCAAX-TL-SURV-ANY-0009B
'100.85.94.164',           #  SNDGCAAX-TL-SURV-ANY-0010B
'100.85.94.136',           #  SNDGCAAX-TL-SURV-AGG-0001A
'100.85.94.138',           #  SNDGCAAX-TL-SURV-AGG-0001B
'100.85.94.142',           #  SNDGCAAX-TL-SURV-DPI-0002B
'100.85.94.143',           #  SNDGCAAX-TL-SURV-DPI-0003B
'100.85.94.144',           #  SNDGCAAX-TL-SURV-DPI-0004B
'100.85.94.141',           #  SNDGCAAX-TL-SURV-DPI-001B
'24.175.134.4',            #  SNDGCAAX-TL-STR-0001
'24.175.134.5',            #  SNDGCAAX-TL-STR-0002
'24.175.134.6',            #  SNDGCAAX-TL-STR-0003
'24.175.134.7',            #  SNDGCAAX-TL-STR-0004
'100.85.46.224',           #  SNLOCA-TL-SURV-ANY-0001A
'100.85.46.225',           #  SNLOCA-TL-SURV-ANY-0001B
'100.85.46.219',           #  SNLOCA-TL-SURV-AGG-0001A
'100.85.46.221',           #  SNLOCA-TL-SURV-AGG-0001B
'100.85.46.226',           #  SNLOCA-TL-SURV-DPI-0001B
'100.86.17.168',           #  SLIDLA-TL-SURV-ANY-0002A
'100.86.17.167',           #  SLIDLA-TL-SURV-ANY-0001B
'100.86.17.169',           #  SLIDLA-TL-SURV-ANY-0002B
'100.86.17.160',           #  SLIDLA-TL-SURV-AGG-0001A
'100.86.17.162',           #  SLIDLA-TL-SURV-AGG-0001B
'100.86.17.165',           #  SLIDLA-TL-SURV-DPI-0001B
'100.85.134.78',           #  DRHMNCEV-TL-SURV-AGG-0001L
'100.85.121.42',           #  SGHLGA-TL-SURV-ANY-0001A
'100.85.121.44',           #  SGHLGA-TL-SURV-ANY-0002A
'100.85.121.46',           #  SGHLGA-TL-SURV-ANY-0003A
'100.85.121.48',           #  SGHLGA-TL-SURV-ANY-0004A
'100.85.121.50',           #  SGHLGA-TL-SURV-ANY-0005A
'100.85.121.52',           #  SGHLGA-TL-SURV-ANY-0006A
'100.85.121.54',           #  SGHLGA-TL-SURV-ANY-0007A
'100.85.121.56',           #  SGHLGA-TL-SURV-ANY-0008A
'100.85.121.58',           #  SGHLGA-TL-SURV-ANY-0009A
'100.85.121.43',           #  SGHLGA-TL-SURV-ANY-0001B
'100.85.121.45',           #  SGHLGA-TL-SURV-ANY-0002B
'100.85.121.47',           #  SGHLGA-TL-SURV-ANY-0003B
'100.85.121.49',           #  SGHLGA-TL-SURV-ANY-0004B
'100.85.121.51',           #  SGHLGA-TL-SURV-ANY-0005B
'100.85.121.53',           #  SGHLGA-TL-SURV-ANY-0006B
'100.85.121.55',           #  SGHLGA-TL-SURV-ANY-0007B
'100.85.121.57',           #  SGHLGA-TL-SURV-ANY-0008B
'100.85.121.59',           #  SGHLGA-TL-SURV-ANY-0009B
'100.85.121.32',           #  SGHLGA-TL-SURV-AGG-0001A
'100.85.121.34',           #  SGHLGA-TL-SURV-AGG-0001B
'100.85.121.36',           #  SGHLGA-TL-SURV-AGG-0001L
'100.85.121.37',           #  SGHLGA-TL-SURV-DPI-0001B
'100.85.121.38',           #  SGHLGA-TL-SURV-DPI-0002B
'100.85.121.39',           #  SGHLGA-TL-SURV-DPI-0003B
'100.85.121.40',           #  SGHLGA-TL-SURV-DPI-0004B
'100.85.121.41',           #  SGHLGA-TL-SURV-DPI-0005B
'69.205.178.97',           #  ESYRNYAW-TL-SURV-ANY-0001A
'69.205.178.99',           #  ESYRNYAW-TL-SURV-ANY-0002A
'69.205.178.101',          #  ESYRNYAW-TL-SURV-ANY-0003A
'69.205.178.103',          #  ESYRNYAW-TL-SURV-ANY-0004A
'69.205.178.105',          #  ESYRNYAW-TL-SURV-ANY-0005A
'69.205.178.107',          #  ESYRNYAW-TL-SURV-ANY-0006A
'69.205.178.109',          #  ESYRNYAW-TL-SURV-ANY-0007A
'69.205.178.111',          #  ESYRNYAW-TL-SURV-ANY-0008A
'69.205.178.98',           #  ESYRNYAW-TL-SURV-ANY-0001B
'69.205.178.100',          #  ESYRNYAW-TL-SURV-ANY-0002B
'69.205.178.102',          #  ESYRNYAW-TL-SURV-ANY-0003B
'69.205.178.104',          #  ESYRNYAW-TL-SURV-ANY-0004B
'69.205.178.106',          #  ESYRNYAW-TL-SURV-ANY-0005B
'69.205.178.108',          #  ESYRNYAW-TL-SURV-ANY-0006B
'69.205.178.110',          #  ESYRNYAW-TL-SURV-ANY-0007B
'69.205.178.112',          #  ESYRNYAW-TL-SURV-ANY-0008B
'69.205.178.89',           #  ESYRNYAW-TL-SURV-AGG-0001A
'69.205.178.91',           #  ESYRNYAW-TL-SURV-AGG-0001B
'69.205.178.94',           #  ESYRNYAW-TL-SURV-DPI-0001B
'69.205.178.95',           #  ESYRNYAW-TL-SURV-DPI-0002B
'69.205.178.96',           #  ESYRNYAW-TL-SURV-DPI-0003B
'100.85.105.192',          #  TAMQFLPM-TL-SURV-ANY-0001A
'100.85.105.194',          #  TAMQFLPM-TL-SURV-ANY-0002A
'100.85.105.196',          #  TAMQFLPM-TL-SURV-ANY-0003A
'100.85.105.195',          #  TAMQFLPM-TL-SURV-ANY-0002B
'100.85.105.197',          #  TAMQFLPM-TL-SURV-ANY-0003B
'100.85.105.185',          #  TAMQFLPM-TL-SURV-AGG-0001A
'100.85.105.187',          #  TAMQFLPM-TL-SURV-AGG-0001B
'100.85.105.189',          #  TAMQFLPM-TL-SURV-AGG-0001L
'100.85.105.190',          #  TAMQFLPM-TL-SURV-DPI-0001B
'100.85.105.191'           #  TAMQFLPM-TL-SURV-DPI-0002B
]

def ping_host(host):
    ping_response = os.system(f"fping -q -c1 -t500 " + host)           
    if(ping_response !=0): no_ping_list.append(host)                  # add to no_ping_list if also not pingable
    return

for i in range(len(hosts)): 
    try: 
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(3)
        sock.connect((hosts[i], 22))
        print(hosts[i] + " Connection successful")
    except socket.timeout:
        print (hosts[i] + " Connection timed out")
        port22_deadprobe_list.append(hosts[i])   
        ping_host(hosts[i])
    except ConnectionRefusedError:
        print(hosts[i] + " Connection refused by the server.")
        port22_deadprobe_list.append(hosts[i]) 
    except socket.gaierror:
        print(hosts[i] + " Invalid address or hostname.")
        port22_deadprobe_list.append(hosts[i]) 
    except Exception as e:
        print(hosts[i] + " An error occurred: {e}")
        port22_deadprobe_list.append(hosts[i]) 
    finally:
        sock.close()      

no_ping ='\n '.join(no_ping_list)
print("PROBES UNPINGABLE")
print(no_ping)

port22_deadprobes ='\n '.join(port22_deadprobe_list)
print("PROBES NOT RESPONDING TO PORT 22 REQUEST")
print(port22_deadprobes)