#! /bin/python

# ######################################################################################################################################################################################################################### 
#  program probe_watch.py
#  for each IP address in the "hosts" array the program will attempt to ping the device and open a port 80 socket.  If fping is unsuccessful the host IP is added to the no_ping list.
#  If the port 80 socket open is unsuccessful the host IP is added to the deadprobes list.  In the event that either is unsuccessful an email is generated containing either an informaional
#  message or an action message is sent (depending on the email recepient's organizational role) via the Charter SNMP mail relay server.  If both are successful a heartbeat email is sent confirming that all ports are 
#  responding.
#  
#  Author: Rich Higgins, RLH Professional Services, Inc / InfinityTech, LLc
#  Date: 2/2025
# #########################################################################################################################################################################################################################

import smtplib
import sys
import socket
import os
import time
import win32com.client as win32

port80_deadprobe_list = []
no_ping_list = []

port80_deadprobes = ""
no_ping = ""

hosts = [
'69.205.178.100',     # ESYRNYAW-TL-SURV-ANY-0002B     ANYCAST POST-ENCRYPTION - QoS RDC Probes - Surveyor
'69.205.178.101',     # ESYRNYAW-TL-SURV-ANY-0003A     ANYCAST POST-ENCRYPTION - QoS RDC Probes - Surveyor
'69.205.178.102',     # ESYRNYAW-TL-SURV-ANY-0003B     ANYCAST POST-ENCRYPTION - QoS RDC Probes - Surveyor
'69.205.178.103',     # ESYRNYAW-TL-SURV-ANY-0004A     ANYCAST POST-ENCRYPTION - QoS RDC Probes - Surveyor
'69.205.178.104',     # ESYRNYAW-TL-SURV-ANY-0004B     ANYCAST POST-ENCRYPTION - QoS RDC Probes - Surveyor
'69.205.178.105',     # ESYRNYAW-TL-SURV-ANY-0005A     ANYCAST POST-ENCRYPTION - QoS RDC Probes - Surveyor
'69.205.178.106',     # ESYRNYAW-TL-SURV-ANY-0005B     ANYCAST POST-ENCRYPTION - QoS RDC Probes - Surveyor
'69.205.178.107',     # ESYRNYAW-TL-SURV-ANY-0006A     ANYCAST POST-ENCRYPTION - QoS RDC Probes - Surveyor
'69.205.178.108',     # ESYRNYAW-TL-SURV-ANY-0006B     ANYCAST POST-ENCRYPTION - QoS RDC Probes - Surveyor
'69.205.178.109',     # ESYRNYAW-TL-SURV-ANY-0007A     RDC-ANYCAST POST-ENCRYPTION - QoS - Surveyor
'69.205.178.110',     # ESYRNYAW-TL-SURV-ANY-0007B     RDC-ANYCAST POST-ENCRYPTION - QoS - Surveyor
'69.205.178.111',     # ESYRNYAW-TL-SURV-ANY-0008A     RDC-ANYCAST POST-ENCRYPTION - QoS - Surveyor
'69.205.178.112',     # ESYRNYAW-TL-SURV-ANY-0008B     RDC-ANYCAST POST-ENCRYPTION - QoS - Surveyor
'69.205.178.82',        # Sentry
'69.205.178.83',        # Sentry
'69.205.178.84',        # Sentry
'69.205.178.85',        # Sentry
'69.205.178.89',     # ESYRNYAW-TL-SURV-AGG-0001A     POST-AGG DOWN - QoS RDC Probes - Surveyor
'69.205.178.91',     # ESYRNYAW-TL-SURV-AGG-0001B     RDC-POST-AGG DOWN - QoS - Surveyor
'69.205.178.93',     # ESYRNYAW-TL-SURV-AGG-0001L     POST-AGG LOCAL UP - QoS RDC Probes - Surveyor
'69.205.178.94',     # ESYRNYAW-TL-SURV-DPI-0001B     POST-DPI B-RAIL - QoS RDC Probes - Surveyor
'69.205.178.95',     # ESYRNYAW-TL-SURV-DPI-0002B     POST-DPI B-RAIL - QoS - Surveyor
'69.205.178.96',     # ESYRNYAW-TL-SURV-DPI-0003B     POST-DPI B-RAIL - QoS RDC Probes - Surveyor
'69.205.178.97',     # ESYRNYAW-TL-SURV-ANY-0001A     ANYCAST POST-ENCRYPTION - QoS RDC Probes - Surveyor
'69.205.178.98',     # ESYRNYAW-TL-SURV-ANY-0001B     ANYCAST POST-ENCRYPTION - QoS RDC Probes - Surveyor
'69.205.178.99',     # ESYRNYAW-TL-SURV-ANY-0002A     ANYCAST POST-ENCRYPTION - QoS RDC Probes - Surveyor
'24.166.156.32',
'100.84.165.49',
'100.84.165.50',
'100.84.165.53',
'100.84.165.55',
'100.84.165.58',
'100.84.165.59',
'100.84.165.60',
'100.84.165.61',
'100.84.165.62',
'100.84.165.63',
'100.84.165.64',
'100.84.165.65',
'100.85.100.30',
'100.85.100.31',
'100.85.100.32',
'100.85.100.33',
'100.85.100.34',
'100.85.100.35',
'100.85.100.36',
'100.85.100.37',
'100.85.100.38',
'100.85.100.41',
'100.85.100.43',
'100.85.100.45',
'100.85.100.46',
'100.85.100.47',
'100.85.100.48',
'100.85.100.49',
'100.85.100.50',
'100.85.100.51',
'100.85.100.52',
'100.85.100.53',
'100.85.100.54',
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
'100.85.105.180',
'100.85.105.181',
'100.85.105.182',
'100.85.105.185',
'100.85.105.187',
'100.85.105.190',
'100.85.105.191',
'100.85.105.192',
'100.85.105.193',
'100.85.105.194',
'100.85.105.195',
'100.85.105.196',
'100.85.105.197',
'100.85.119.104',
'100.85.119.108',
'100.85.119.110',
'100.85.119.113',
'100.85.119.114',
'100.85.119.115',
'100.85.119.116',
'100.85.119.117',
'100.85.121.22',
'100.85.121.23',
'100.85.121.24',
'100.85.121.25',
'100.85.121.26',
'100.85.121.27',
'100.85.121.32',
'100.85.121.34',
'100.85.121.37',
'100.85.121.38',
'100.85.121.39',
'100.85.121.40',
'100.85.121.42',
'100.85.121.43',
'100.85.121.44',
'100.85.121.45',
'100.85.121.46',
'100.85.121.48',
'100.85.121.49',
'100.85.121.50',
'100.85.121.52',
'100.85.121.54',
'100.85.121.55',
'100.85.127.178',
'100.85.127.179',
'100.85.127.182',
'100.85.127.183',
'100.85.127.184',
'100.85.127.187',
'100.85.127.189',
'100.85.127.192',
'100.85.127.193',
'100.85.127.194',
'100.85.127.195',
'100.85.127.196',
'100.85.127.197',
'100.85.127.198',
'100.85.134.111',
'100.85.134.112',
'100.85.134.113',
'100.85.134.114',
'100.85.134.68',
'100.85.134.69',
'100.85.134.70',
'100.85.134.71',
'100.85.134.74',
'100.85.134.76',
'100.85.134.79',
'100.85.134.80',
'100.85.134.81',
'100.85.134.82',
'100.85.134.83',
'100.85.134.84',
'100.85.134.85',
'100.85.134.86',
'100.85.134.87',
'100.85.134.88',
'100.85.134.89',
'100.85.134.90',
'100.85.36.101',
'100.85.36.103',
'100.85.36.106',
'100.85.36.107',
'100.85.36.113',
'100.85.36.114',
'100.85.36.115',
'100.85.36.116',
'100.85.36.117',
'100.85.36.118',
'100.85.36.119',
'100.85.36.120',
'100.85.36.94',
'100.85.36.95',
'100.85.36.96',
'100.85.40.100',
'100.85.40.101',
'100.85.40.102',
'100.85.40.103',
'100.85.40.104',
'100.85.40.105',
'100.85.40.106',
'100.85.40.107',
'100.85.40.82',
'100.85.40.83',
'100.85.40.84',
'100.85.40.85',
'100.85.40.86',
'100.85.40.90',
'100.85.40.92',
'100.85.40.95',
'100.85.40.96',
'100.85.40.97',
'100.85.40.98',
'100.85.40.99',
'100.85.44.42',
'100.85.44.43',
'100.85.44.44',
'100.85.44.45',
'100.85.44.47',
'100.85.44.49',
'100.85.44.52',
'100.85.44.53',
'100.85.44.54',
'100.85.44.55',
'100.85.44.56',
'100.85.44.57',
'100.85.46.216',
'100.85.46.219',
'100.85.46.221',
'100.85.46.224',
'100.85.46.225',
'100.85.46.226',
'100.85.94.128',
'100.85.94.129',
'100.85.94.130',
'100.85.94.131',
'100.85.94.132',
'100.85.94.133',
'100.85.94.136',
'100.85.94.138',
'100.85.94.141',
'100.85.94.142',
'100.85.94.143',
'100.85.94.147',
'100.85.94.148',
'100.85.94.149',
'100.85.94.151',
'100.86.17.156',
'100.86.17.157',
'100.86.17.160',
'100.86.17.162',
'100.86.17.165',
'107.8.232.100',
'107.8.232.101',
'107.8.232.102',
'107.8.232.103',
'107.8.232.104',
'107.8.232.105',
'107.8.232.76',
'107.8.232.77',
'107.8.232.78',
'107.8.232.79',
'107.8.232.80',
'107.8.232.82',
'107.8.232.83',
'107.8.232.84',
'107.8.232.85',
'107.8.232.88',
'107.8.232.90',
'107.8.232.93',
'107.8.232.94',
'107.8.232.96',
'107.8.232.97',
'107.8.232.98',
'107.8.232.99',
'159.111.0.70',
'159.111.0.71',
'159.111.0.74',
# '172.19.91.195',                                      # unreachable from desktop
# '172.19.91.196',                                      # unreachable from desktop
# '172.19.91.197',                                      # unreachable from desktop
# '172.19.91.198',                                      # unreachable from desktop
# '172.19.91.199',                                      # unreachable from desktop
'172.26.198.20',
'172.26.198.23',
# '172.27.142.34',                                      # unreachable from desktop
# '172.27.142.35',                                      # unreachable from desktop
# '172.27.142.36',                                      # unreachable from desktop
# '172.27.142.37',                                      # unreachable from desktop
'172.29.210.91',     # BHAM01-TS-SMD-0001   Post AGG DOWN - Surveyor
'172.29.210.92',
'172.29.210.93',
'172.29.210.94',
'22.83.198.197',
'22.83.198.198',
'22.83.198.199',
'22.83.198.200',
'22.83.198.201',
'22.83.198.202',
'22.83.198.203',
'24.166.148.136',
'100.80.49.112',      # CHRNCTR-TL-SENT-ENC-0001S     POST-ENCODE ABR - SENTRY
# '100.80.113.149',
'100.80.49.113',      # CHRNCTR-TL-SENT-ENC-0002S     POST-ENCODE ABR - SENTRY
'100.80.49.114',      # CHRNCTR-TL-SENT-ENC-0003S     POST-ENCODE ABR - SENTRY
'100.80.49.115',      # CHRNCTR-TL-SENT-ENC-0004S     POST-ENCODE ABR - SENTRY
'100.80.49.116',      # CHRNCTR-TL-SENT-ENC-0005S     POST-ENCODE ABR - SENTRY
'100.80.49.117',      # CHRNCTR-TL-SENT-ENC-0006S     POST-ENCODE ABR - SENTRY
'100.80.49.118',      # CHRNCTR-TL-SENT-ENC-0007S     POST-ENCODE ABR - SENTRY
'100.80.49.119',      # CHRNCTR-TL-SENT-ENC-0008S     POST-ENCODE ABR - SENTRY
'100.80.49.120',      # CHRNCTR-TL-SENT-ENC-0009S     POST-ENCODE ABR - SENTRY
'100.80.49.149',      # CHRNCTR-TL-SENT-ENC-0017C     POST-ENCODE LINEAR - SENTRY
'100.80.49.150',      # CHRNCTR-TL-SENT-ENC-0018C     POST-ENCODE LINEAR - SENTRY
'100.80.49.151',      # CHRNCTR-TL-SENT-ENC-0019C     POST-ENCODE LINEAR - SENTRY
'100.80.49.152',      # CHRNCTR-TL-SENT-ENC-0020C     POST-ENCODE LINEAR - SENTRY
'100.80.49.153',      # CHRNCTR-TL-SENT-ENC-0021C     POST-ENCODE LINEAR - SENTRY
'100.80.49.154',      # CHRNCTR-TL-SENT-ENC-0022C     POST-ENCODE LINEAR - SENTRY
'100.80.113.114',     # ENWDCOCD-TL-SENT-ENC-0001S    POST-ENCODE ABR - SENTRY
'100.80.113.115',     # ENWDCOCD-TL-SENT-ENC-0002S    POST-ENCODE ABR - SENTRY
'100.80.113.116',     # ENWDCOCD-TL-SENT-ENC-0003S    POST-ENCODE ABR - SENTRY
'100.80.113.117',     # ENWDCOCD-TL-SENT-ENC-0004S    POST-ENCODE ABR - SENTRY
'100.80.113.118',     # ENWDCOCD-TL-SENT-ENC-0005S    POST-ENCODE ABR - SENTRY
'100.80.113.119',     # ENWDCOCD-TL-SENT-ENC-0006S    POST-ENCODE ABR - SENTRY
'100.80.113.120',     # ENWDCOCD-TL-SENT-ENC-0007S    POST-ENCODE ABR - SENTRY
'100.80.113.121',     # ENWDCOCD-TL-SENT-ENC-0008S    POST-ENCODE ABR - SENTRY
'100.80.113.122',     # ENWDCOCD-TL-SENT-ENC-0009S    POST-ENCODE ABR - SENTRY
'100.80.113.140',     # ENWDCOCD-TL-SENT-ENC-0017C    POST-ENCODE LINEAR - SENTRY
'100.80.113.141',     # ENWDCOCD-TL-SENT-ENC-0018C    POST-ENCODE LINEAR - SENTRY
'100.80.113.142',     # ENWDCOCD-TL-SENT-ENC-0019C    POST-ENCODE LINEAR - SENTRY
'100.80.113.143',     # ENWDCOCD-TL-SENT-ENC-0020C    POST-ENCODE LINEAR - SENTRY
'100.80.113.144',     # ENWDCOCD-TL-SENT-ENC-0021C    POST-ENCODE LINEAR - SENTRY
'100.80.113.145',     # ENWDCOCD-TL-SENT-ENC-0022C    POST-ENCODE LINEAR - SENTRY
'24.175.136.64',      # DRHMNCEV-TL-SENT-ACQ-0001N    POST-TVRO IRD - SENTRY
'24.175.136.65',      # DRHMNCEV-TL-SENT-ACQ-0002N    POST-TVRO IRD - SENTRY
'24.175.136.66',      # DRHMNCEV-TL-SENT-ACQ-0003N    POST-TVRO IRD - SENTRY
'24.175.136.67',      # DRHMNCEV-TL-SENT-ACQ-0004N    POST-TVRO IRD - SENTRY
'24.175.136.68',      # DRHMNCEV-TL-SENT-ACQ-0005N    POST-TVRO IRD - SENTRY
'24.175.134.13',      # SNDGCAAX-TL-SENT-ACQ-0001N    POST-TVRO IRD - SENTRY
'24.175.134.14',      # SNDGCAAX-TL-SENT-ACQ-0002N    POST-TVRO IRD - SENTRY
'24.175.134.15',      # SNDGCAAX-TL-SENT-ACQ-0003N    POST-TVRO IRD - SENTRY
'24.175.134.16',      # SNDGCAAX-TL-SENT-ACQ-0004N    POST-TVRO IRD - SENTRY
'24.175.134.17',      # SNDGCAAX-TL-SENT-ACQ-0005N    POST-TVRO IRD - SENTRY
'100.80.49.121',      # CHRNCTR-TL-SENT-ACQ-0001T     TERRESTRIAL - SENTRY 
'24.166.154.232',     # CHRCNCTR-TK-ENC-0001          POST-ENCODE LINEAR - SENTRY
'24.166.154.233',     # CHRCNCTR-TK-ENC-0002          POST-ENCODE LINEAR - SENTRY
'24.166.154.234',     # CHRCNCTR-TK-ENC-0003          POST-ENCODE LINEAR - SENTRY
'24.166.154.235',     # CHRCNCTR-TK-ENC-0004          POST-ENCODE LINEAR - SENTRY
'24.166.154.236',     # CHRCNCTR-TK-ENC-0005          POST-ENCODE LINEAR - SENTRY
'24.166.154.239',     # CHRCNCTR-TK-ENC-0006          POST-ENCODE LINEAR - SENTRY
'24.166.154.240',     # CHRCNCTR-TK-ENC-0007          POST-ENCODE LINEAR - SENTRY
'24.166.156.24',      # CHRCNCTR-TK-ENC-0008          POST-ENCODE LINEAR - SENTRY
'24.166.156.25',      # CHRCNCTR-TK-ENC-0009          POST-ENCODE LINEAR - SENTRY
'24.166.156.26',      # CHRCNCTR-TK-ENC-0010          POST-ENCODE LINEAR - SENTRY
'24.166.156.27',      # CHRCNCTR-TK-ENC-0011          POST-ENCODE LINEAR - SENTRY
'24.166.156.28',      # CHRCNCTR-TK-ENC-0012          POST-ENCODE LINEAR - SENTRY
'24.166.156.30',      # CHRCNCTR-TK-ENC-0014          POST-ENCODE LINEAR - SENTRY
'24.166.156.31',      # CHRCNCTR-TK-ENC-0015          POST-ENCODE LINEAR - SENTRY
'24.166.156.32',      # CHRCNCTR-TK-ENC-0016          POST-ENCODE LINEAR - SENTRY
'100.80.113.123',     # ENWDCOCD-TL-SENT-ACQ-0001T    TERRESTRIAL - SENTRY
'69.76.108.250',      # ENWDCOCD-TK-ENC-0001          POST-ENCODE LINEAR - SENTRY
'69.76.108.251',      # ENWDCOCD-TK-ENC-0002          POST-ENCODE LINEAR - SENTRY
'69.76.108.252',      # ENWDCOCD-TK-ENC-0003          POST-ENCODE LINEAR - SENTRY
'69.76.108.253',      # ENWDCOCD-TK-ENC-0004          POST-ENCODE LINEAR - SENTRY
'69.76.108.254',      # ENWDCOCD-TK-ENC-0005          POST-ENCODE LINEAR - SENTRY
'69.76.108.232',      # ENWDCOCD-TK-ENC-0006          POST-ENCODE LINEAR - SENTRY
'69.76.108.233',      # ENWDCOCD-TK-ENC-0007          POST-ENCODE LINEAR - SENTRY
'69.76.120.132',      # ENWDCOCD-TK-ENC-0008          POST-ENCODE LINEAR - SENTRY
'69.76.120.133',      # ENWDCOCD-TK-ENC-0009          POST-ENCODE LINEAR - SENTRY
'69.76.120.134',      # ENWDCOCD-TK-ENC-0010          POST-ENCODE LINEAR - SENTRY
'69.76.120.135',      # ENWDCOCD-TK-ENC-0011          POST-ENCODE LINEAR - SENTRY
'69.76.120.136',      # ENWDCOCD-TK-ENC-0012          POST-ENCODE LINEAR - SENTRY
'69.76.120.137',      # ENWDCOCD-TK-ENC-0013          POST-ENCODE LINEAR - SENTRY
'69.76.120.138',      # ENWDCOCD-TK-ENC-0014          POST-ENCODE LINEAR - SENTRY
'69.76.120.139',      # ENWDCOCD-TK-ENC-0015          POST-ENCODE LINEAR - SENTRY
'69.76.120.140',      # ENWDCOCD-TK-ENC-0016          POST-ENCODE LINEAR - SENTRY
'24.175.136.70',      # DRHMNCEV-TL-SENT-ACQ-0006N    POST-TVRO IRD - SENTRY
'24.175.134.18',      # SNDGCAAX-TL-SENT-ACQ-0006N    POST-TVRO IRD - SENTRY
'100.80.49.155',      # CHRCNCTR-TL-SURV-TPT-0001     PRE-ENCODE - SURVEYOR
'100.80.49.156',      # CHRCNCTR-TL-SURV-TPT-0002     PRE-ENCODE - SURVEYOR
'100.80.49.157',      # CHRCNCTR-TL-SURV-TPT-0003     PRE-ENCODE - SURVEYOR
'100.80.49.158',      # CHRCNCTR-TL-SURV-TPT-0004     PRE-ENCODE - SURVEYOR
'100.80.49.159',      # CHRCNCTR-TL-SURV-TPT-0005     PRE-ENCODE - SURVEYOR
'100.80.113.146',     # ENWDCOCD-TL-SURV-TPT-0001     PRE-ENCODE - SURVEYOR
'100.80.113.147',     # ENWDCOCD-TL-SURV-TPT-0002     PRE-ENCODE - SURVEYOR
'100.80.113.148',     # ENWDCOCD-TL-SURV-TPT-0003     PRE-ENCODE - SURVEYOR
'100.80.113.149',     # ENWDCOCD-TL-SURV-TPT-0004     PRE-ENCODE - SURVEYOR
'100.80.113.150',     # ENWDCOCD-TL-SURV-TPT-0005     PRE-ENCODE - SURVEYOR
'24.175.142.4',       # DRHMNCEV-IQ-STR-0001          POST-TVRO DCM - SURVEYOR
'24.175.142.5',       # DRHMNCEV-IQ-STR-0002          POST-TVRO DCM - SURVEYOR
'24.175.142.6',       # DRHMNCEV-IQ-STR-0003          POST-TVRO DCM - SURVEYOR
'24.175.142.7',       # DRHMNCEV-IQ-STR-0004          POST-TVRO DCM - SURVEYOR
'24.175.134.4',       # SNDGCAAX-IQ-STR-0001          POST-TVRO DCM - SURVEYOR
'24.175.134.5',       # SNDGCAAX-IQ-STR-0002          POST-TVRO DCM - SURVEYOR
'24.175.134.6',       # SNDGCAAX-IQ-STR-0003          POST-TVRO DCM - SURVEYOR
'24.175.134.7'        # SNDGCAAX-IQ-STR-0004          POST-TVRO DCM - SURVEYOR
]

def send_email(recipient, subject, body, attachment_path=None):
    try:
        # Initialize Outlook application
        outlook = win32.Dispatch('outlook.application')
        mail = outlook.CreateItem(0)  # 0 indicates a mail item

        # Set email properties
        mail.To = recipient
        mail.Subject = subject
        # mail.Body = body
        mail.HtmlBody = body

        # Attach a file if provided
        if attachment_path:
            mail.Attachments.Add(attachment_path)

        # Send the email
        mail.Send()
        print(f"Email sent successfully to {recipient}!")
    except Exception as e:
        print(f"An error occurred: {e}")

for i in range(len(hosts)): 
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(3)
    result = sock.connect_ex((hosts[i], 80))
    if (result != 0) and ('22' not in hosts[i]):                                 ###  check for error in port 80 and add to deadprobe list unless IP is in RFC1918 space
        port80_deadprobe_list.append(hosts[i])
        # ping_response = os.system(f"/usr/sbin/fping -q -c1 -t1000 "  +  hosts[i] )
        ping_response = os.system(f"ping /n 1 "  +  hosts[i] )
        print(ping_response)

        if ping_response == 1: no_ping_list.append(hosts[i])
        
sock.close()                                                                     ### may or may not be necessary but won't hurt either...

port80_deadprobes ='<br>'.join(port80_deadprobe_list)
no_ping ='<br>'.join(no_ping_list)

action_subject = 'Action Required Alert from Probe Watch'
info_subject = 'Informational Alert from Probe Watch'
heartbeat_subject = 'Heartbeat Alert from Probe Watch'

action_message = '<b>The following probe(s) is(are) not responding to port 80 requests.</b><br><br>  Check probe processes are in running status. <br>' + port80_deadprobes + '<br><br><b>The following probe(s) is(are) also not pingable.  Please dispatch ISP. </b><br>' + no_ping + '<br><br><i>This is a system generated email.  Please do not respond to this email address.</i>'
info_message = '<b>The following probe(s) is(are) not responding to port 80 requests </b><br><br>' + port80_deadprobes + '<br><br><b>The following probe(s) is(are) also not pingable.</b><br>' + no_ping + '<br><br><i>This is a system generated email.  Please do not respond to this email address.</i>'
heartbeat_message = 'All hosts are responding to port 80 requests <br><br><br><i>This is a system generated email.  Please do not respond to this email address.</i>'

attachment = ""  # Optional: Provide a valid file path or set to None

# send_email(recipient_email, email_subject, info_message, attachment)

if port80_deadprobe_list:     # send email alert(s) on failure
    # send_email('jim.brewer@charter.com', action_subject, action_message, attachment)
    # send_email('cliff.davidson@charter.com', action_subject, action_message, attachment)
    # send_email('c-rich.higgins@charter.com', action_subject, action_message, attachment)
    send_email('c-rich.higgins@charter.com', info_subject, info_message, attachment)
    # send_email('mathew.kaswinkel@charter.com', info_subject, info_message, attachment)
    # send_email('brandon.hoffman@charter.com', info_subject, info_message, attachment)
    # send_email('kyle.schneider@charter.com', info_subject, info_message, attachment)
    
else:                   # send heartbeat message
    send_email('c-rich.higgins@charter.com', heartbeat_subject, heartbeat_message, attachment)
      
