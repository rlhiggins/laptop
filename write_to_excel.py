import pandas as pd
import openpyxl
import psycopg2
import csv
import requests                                                                                 #
import json                                                                                     #
import re
from openpyxl import load_workbook

counter = count = 0                                                                                     #
service_list = []

# LIST OF VDCM IP'S AND ASSOCIATED PROBE NAMES

vDCM_data = [
    # {
    #     'location':'ALLENDALE',
    #     'IP':'100.84.104.28',
    #     'probe_hostname':'ALDLMI-TL-SURV-ANY-0001A'
    # },
    # {
    #     'location':'ALLENDALE',
    #     'IP':'100.84.104.30',
    #     'probe_hostname':'ALDLMI-TL-SURV-ANY-0001A.'
    # },
    # {
    #     'location':'ALLENDALE',
    #     'IP':'100.84.104.29',
    #     'probe_hostname':'ALDLMI-TL-SURV-ANY-0001B'
    # },
    # {
    #     'location':'ALLENDALE',
    #     'IP':'100.84.104.31',
    #     'probe_hostname':'ALDLMI-TL-SURV-ANY-0001B.'
    # },
    # {
    #     'location':'ALLENDALE',
    #     'IP':'100.84.104.32',
    #     'probe_hostname':'ALDLMI-TL-SURV-ANY-0002A'
    # },
    # {
    #     'location':'ALLENDALE',
    #     'IP':'100.84.104.34',
    #     'probe_hostname':'ALDLMI-TL-SURV-ANY-0002A.'
    # },
    # {
    #     'location':'ALLENDALE',
    #     'IP':'100.84.104.33',
    #     'probe_hostname':'ALDLMI-TL-SURV-ANY-0002B'
    # },
    # {
    #     'location':'ALLENDALE',
    #     'IP':'100.84.104.35',
    #     'probe_hostname':'ALDLMI-TL-SURV-ANY-0002B.'
    # },
    # {
    #     'location':'ALLENDALE',
    #     'IP':'100.85.36.66',
    #     'probe_hostname':'ALDLMI-TL-SURV-ANY-0003A'
    # },
    # {
    #     'location':'ALLENDALE',
    #     'IP':'100.85.36.68',
    #     'probe_hostname':'ALDLMI-TL-SURV-ANY-0003A.'
    # },
    # {
    #     'location':'ALLENDALE',
    #     'IP':'100.85.36.67',
    #     'probe_hostname':'ALDLMI-TL-SURV-ANY-0003B'
    # },
    # {
    #     'location':'ALLENDALE',
    #     'IP':'100.85.36.69',
    #     'probe_hostname':'ALDLMI-TL-SURV-ANY-0003B.'
    # },
    {
        'location':'CLEVELAND HEIGHTS',
        'IP':'100.84.104.28',
        'probe_hostname':'CLHGOHCC-TL-SURV-ANY-0001A'
    },
    {
        'location':'CLEVELAND HEIGHTS',
        'IP':'100.84.104.30',
        'probe_hostname':'CLHGOHCC-TL-SURV-ANY-0001A.'
    },
    {
        'location':'CLEVELAND HEIGHTS',
        'IP':'100.84.104.29',
        'probe_hostname':'CLHGOHCC-TL-SURV-ANY-0001B'
    },
    {
        'location':'CLEVELAND HEIGHTS',
        'IP':'100.84.104.31',
        'probe_hostname':'CLHGOHCC-TL-SURV-ANY-0001B.'
    },
    {
        'location':'CLEVELAND HEIGHTS',
        'IP':'100.84.104.32',
        'probe_hostname':'CLHGOHCC-TL-SURV-ANY-0002A'
    },
    {
        'location':'CLEVELAND HEIGHTS',
        'IP':'100.84.104.34',
        'probe_hostname':'CLHGOHCC-TL-SURV-ANY-0002A.'
    },
    {
        'location':'CLEVELAND HEIGHTS',
        'IP':'100.84.104.33',
        'probe_hostname':'CLHGOHCC-TL-SURV-ANY-0002B'
    },
    {
        'location':'CLEVELAND HEIGHTS',
        'IP':'100.84.104.35',
        'probe_hostname':'CLHGOHCC-TL-SURV-ANY-0002B.'
    },
    # {
    #     'location':'COLUMBUS',
    #     'IP':'107.8.232.40',
    #     'probe_hostname':'CLMKOHPE-TL-SURV-ANY-0001A'
    # },
    # {
    #     'location':'COLUMBUS',
    #     'IP':'107.8.232.42',
    #     'probe_hostname':'CLMKOHPE-TL-SURV-ANY-0001A.'
    # },
    # {
    #     'location':'COLUMBUS',
    #     'IP':'107.8.232.44',
    #     'probe_hostname':'CLMKOHPE-TL-SURV-ANY-0001A..'
    # },
    # {
    #     'location':'COLUMBUS',
    #     'IP':'107.8.232.46',
    #     'probe_hostname':'CLMKOHPE-TL-SURV-ANY-0001A...'
    # },
    # {
    #     'location':'COLUMBUS',
    #     'IP':'107.8.232.41',
    #     'probe_hostname':'CLMKOHPE-TL-SURV-ANY-0001B'
    # },
    # {
    #     'location':'COLUMBUS',
    #     'IP':'107.8.232.43',
    #     'probe_hostname':'CLMKOHPE-TL-SURV-ANY-0001B.'
    # },
    # {
    #     'location':'COLUMBUS',
    #     'IP':'107.8.232.45',
    #     'probe_hostname':'CLMKOHPE-TL-SURV-ANY-0001B..'
    # },
    # {
    #     'location':'COLUMBUS',
    #     'IP':'107.8.232.47',
    #     'probe_hostname':'CLMKOHPE-TL-SURV-ANY-0001B...'
    # },
    # {
    #     'location':'COLUMBUS',
    #     'IP':'107.8.232.72',
    #     'probe_hostname':'CLMKOHPE-TL-SURV-ANY-0002A'
    # },
    # {
    #     'location':'COLUMBUS',
    #     'IP':'107.8.232.74',
    #     'probe_hostname':'CLMKOHPE-TL-SURV-ANY-0002A.'
    # },
    # {
    #     'location':'COLUMBUS',
    #     'IP':'107.8.232.73',
    #     'probe_hostname':'CLMKOHPE-TL-SURV-ANY-0002B'
    # },
    # {
    #     'location':'COLUMBUS',
    #     'IP':'107.8.232.75',
    #     'probe_hostname':'CLMKOHPE-TL-SURV-ANY-0002B.'
    # },
    # {
    #     'location':'DALLAS (CHENAULT)',
    #     'IP':'24.174.45.50',
    #     'probe_hostname':'DLLBTXLB-TL-SURV-ANY-0004A'
    # },
    # {
    #     'location':'DALLAS (CHENAULT)',
    #     'IP':'24.174.45.52',
    #     'probe_hostname':'DLLBTXLB-TL-SURV-ANY-0004B'
    # },
    # {
    #     'location':'DALLAS (CHENAULT)',
    #     'IP':'24.174.45.54',
    #     'probe_hostname':'DLLBTXLB-TL-SURV-ANY-0005A'
    # },
    # {
    #     'location':'DALLAS (CHENAULT)',
    #     'IP':'24.174.45.56',
    #     'probe_hostname':'DLLBTXLB-TL-SURV-ANY-0005B'
    # },
    # {
    #     'location':'DALLAS (CHENAULT)',
    #     'IP':'24.174.45.58',
    #     'probe_hostname':'DLLBTXLB-TL-SURV-ANY-0006A'
    # },
    # {
    #     'location':'DALLAS (CHENAULT)',
    #     'IP':'24.174.45.60',
    #     'probe_hostname':'DLLBTXLB-TL-SURV-ANY-0006B'
    # },
    # {
    #     'location':'DALLAS (CHENAULT)',
    #     'IP':'100.85.100.18',
    #     'probe_hostname':'DLLBTXLB-TL-SURV-ANY-0007A'
    # },
    # {
    #     'location':'DALLAS (CHENAULT)',
    #     'IP':'100.85.100.20',
    #     'probe_hostname':'DLLBTXLB-TL-SURV-ANY-0007A.'
    # },
    # {
    #     'location':'DALLAS (CHENAULT)',
    #     'IP':'100.85.100.19',
    #     'probe_hostname':'DLLBTXLB-TL-SURV-ANY-0007B'
    # },
    # {
    #     'location':'DALLAS (CHENAULT)',
    #     'IP':'100.85.100.21',
    #     'probe_hostname':'DLLBTXLB-TL-SURV-ANY-0007B.'
    # },
    # {
    #     'location':'DALLAS (CHENAULT)',
    #     'IP':'100.85.100.22',
    #     'probe_hostname':'DLLBTXLB-TL-SURV-ANY-0008A'
    # },
    # {
    #     'location':'DALLAS (CHENAULT)',
    #     'IP':'100.85.100.24',
    #     'probe_hostname':'DLLBTXLB-TL-SURV-ANY-0008A.'
    # },
    # {
    #     'location':'DALLAS (CHENAULT)',
    #     'IP':'100.85.100.23',
    #     'probe_hostname':'DLLBTXLB-TL-SURV-ANY-0008B'
    # },
    # {
    #     'location':'DALLAS (CHENAULT)',
    #     'IP':'100.85.100.25',
    #     'probe_hostname':'DLLBTXLB-TL-SURV-ANY-0008B.'
    # },
    # {
    #     'location':'DALLAS (CHENAULT)',
    #     'IP':'100.85.100.26',
    #     'probe_hostname':'DLLBTXLB-TL-SURV-ANY-0009A'
    # },
    # {
    #     'location':'DALLAS (CHENAULT)',
    #     'IP':'100.85.100.28',
    #     'probe_hostname':'DLLBTXLB-TL-SURV-ANY-0009A.'
    # },
    # {
    #     'location':'DALLAS (CHENAULT)',
    #     'IP':'100.85.100.27',
    #     'probe_hostname':'DLLBTXLB-TL-SURV-ANY-0009B'
    # },
    # {
    #     'location':'DALLAS (CHENAULT)',
    #     'IP':'100.85.100.29',
    #     'probe_hostname':'DLLBTXLB-TL-SURV-ANY-0009B.'
    # },
    # {
    #     'location':'RALIEGH',
    #     'IP':'100.85.134.46',
    #     'probe_hostname':'DRHMNCEV-TL-SURV-ANY-0001A'
    # },
    # {
    #     'location':'RALIEGH',
    #     'IP':'100.85.134.48',
    #     'probe_hostname':'DRHMNCEV-TL-SURV-ANY-0001A.'
    # },
    # {
    #     'location':'RALIEGH',
    #     'IP':'100.85.134.47',
    #     'probe_hostname':'DRHMNCEV-TL-SURV-ANY-0001B'
    # },
    # {
    #     'location':'RALIEGH',
    #     'IP':'100.85.134.49',
    #     'probe_hostname':'DRHMNCEV-TL-SURV-ANY-0001B.'
    # },
    # {
    #     'location':'RALIEGH',
    #     'IP':'100.85.134.50',
    #     'probe_hostname':'DRHMNCEV-TL-SURV-ANY-0002A'
    # },
    # {
    #     'location':'RALIEGH',
    #     'IP':'100.85.134.52',
    #     'probe_hostname':'DRHMNCEV-TL-SURV-ANY-0002A.'
    # },
    # {
    #     'location':'RALIEGH',
    #     'IP':'100.85.134.51',
    #     'probe_hostname':'DRHMNCEV-TL-SURV-ANY-0002B'
    # },
    # {
    #     'location':'RALIEGH',
    #     'IP':'100.85.134.53',
    #     'probe_hostname':'DRHMNCEV-TL-SURV-ANY-0002B.'
    # },
    # {
    #     'location':'RALIEGH',
    #     'IP':'100.85.134.42',
    #     'probe_hostname':'DRHMNCEV-TL-SURV-ANY-0003A'
    # },
    # {
    #     'location':'RALIEGH',
    #     'IP':'100.85.134.44',
    #     'probe_hostname':'DRHMNCEV-TL-SURV-ANY-0003A.'
    # },
    # {
    #     'location':'RALIEGH',
    #     'IP':'100.85.134.43',
    #     'probe_hostname':'DRHMNCEV-TL-SURV-ANY-0003B'
    # },
    # {
    #     'location':'RALIEGH',
    #     'IP':'100.85.134.45',
    #     'probe_hostname':'DRHMNCEV-TL-SURV-ANY-0003B.'
    # },
    # {
    #     'location':'RALIEGH',
    #     'IP':'100.85.134.58',
    #     'probe_hostname':'DRHMNCEV-TL-SURV-ANY-0004A'
    # },
    # {
    #     'location':'RALIEGH',
    #     'IP':'100.85.134.60',
    #     'probe_hostname':'DRHMNCEV-TL-SURV-ANY-0004A.'
    # },
    # {
    #     'location':'RALIEGH',
    #     'IP':'100.85.134.59',
    #     'probe_hostname':'DRHMNCEV-TL-SURV-ANY-0004B'
    # },
    # {
    #     'location':'RALIEGH',
    #     'IP':'100.85.134.61',
    #     'probe_hostname':'DRHMNCEV-TL-SURV-ANY-0004B.'
    # },
    # {
    #     'location':'RALIEGH',
    #     'IP':'100.85.134.54',
    #     'probe_hostname':'DRHMNCEV-TL-SURV-ANY-0005A'
    # },
    # {
    #     'location':'RALIEGH',
    #     'IP':'100.85.134.56',
    #     'probe_hostname':'DRHMNCEV-TL-SURV-ANY-0005A.'
    # },
    # {
    #     'location':'RALIEGH',
    #     'IP':'100.85.134.55',
    #     'probe_hostname':'DRHMNCEV-TL-SURV-ANY-0005B'
    # },
    # {
    #     'location':'RALIEGH',
    #     'IP':'100.85.134.57',
    #     'probe_hostname':'DRHMNCEV-TL-SURV-ANY-0005B.'
    # },
    # {
    #     'location':'SYRACUSE',
    #     'IP':'69.205.178.4',
    #     'probe_hostname':'ESYRNYAW-TL-SURV-ANY-0001A'
    # },
    # {
    #     'location':'SYRACUSE',
    #     'IP':'69.205.178.8',
    #     'probe_hostname':'ESYRNYAW-TL-SURV-ANY-0001A.'
    # },
    # {
    #     'location':'SYRACUSE',
    #     'IP':'69.205.178.12',
    #     'probe_hostname':'ESYRNYAW-TL-SURV-ANY-0001A..'
    # },
    # {
    #     'location':'SYRACUSE',
    #     'IP':'69.205.178.6',
    #     'probe_hostname':'ESYRNYAW-TL-SURV-ANY-0001B'
    # },
    # {
    #     'location':'SYRACUSE',
    #     'IP':'69.205.178.10',
    #     'probe_hostname':'ESYRNYAW-TL-SURV-ANY-0001B.'
    # },
    # {
    #     'location':'SYRACUSE',
    #     'IP':'69.205.178.14',
    #     'probe_hostname':'ESYRNYAW-TL-SURV-ANY-0001B..'
    # },
    # {
    #     'location':'SYRACUSE',
    #     'IP':'69.205.178.54',
    #     'probe_hostname':'ESYRNYAW-TL-SURV-ANY-0002A'
    # },
    # {
    #     'location':'SYRACUSE',
    #     'IP':'69.205.178.56',
    #     'probe_hostname':'ESYRNYAW-TL-SURV-ANY-0002A.'
    # },
    # {
    #     'location':'SYRACUSE',
    #     'IP':'100.84.165.66',
    #     'probe_hostname':'ESYRNYAW-TL-SURV-ANY-0002A..'
    # },
    # {
    #     'location':'SYRACUSE',
    #     'IP':'100.84.165.68',
    #     'probe_hostname':'ESYRNYAW-TL-SURV-ANY-0002A...'
    # },
    # {
    #     'location':'SYRACUSE',
    #     'IP':'69.205.178.55',
    #     'probe_hostname':'ESYRNYAW-TL-SURV-ANY-0002B'
    # },
    # {
    #     'location':'SYRACUSE',
    #     'IP':'69.205.178.57',
    #     'probe_hostname':'ESYRNYAW-TL-SURV-ANY-0002B.'
    # },
    # {
    #     'location':'SYRACUSE',
    #     'IP':'100.84.165.67',
    #     'probe_hostname':'ESYRNYAW-TL-SURV-ANY-0002B..'
    # },
    # {
    #     'location':'SYRACUSE',
    #     'IP':'100.84.165.69',
    #     'probe_hostname':'ESYRNYAW-TL-SURV-ANY-0002B...'
    # },
    # {
    #     'location':'SYRACUSE',
    #     'IP':'69.205.178.58',
    #     'probe_hostname':'ESYRNYAW-TL-SURV-ANY-0003A'
    # },
    # {
    #     'location':'SYRACUSE',
    #     'IP':'69.205.178.62',
    #     'probe_hostname':'ESYRNYAW-TL-SURV-ANY-0003A.'
    # },
    # {
    #     'location':'SYRACUSE',
    #     'IP':'69.205.178.64',
    #     'probe_hostname':'ESYRNYAW-TL-SURV-ANY-0003A..'
    # },
    # {
    #     'location':'SYRACUSE',
    #     'IP':'69.205.178.59',
    #     'probe_hostname':'ESYRNYAW-TL-SURV-ANY-0003B'
    # },
    # {
    #     'location':'SYRACUSE',
    #     'IP':'69.205.178.63',
    #     'probe_hostname':'ESYRNYAW-TL-SURV-ANY-0003B.'
    # },
    # {
    #     'location':'SYRACUSE',
    #     'IP':'69.205.178.65',
    #     'probe_hostname':'ESYRNYAW-TL-SURV-ANY-0003B..'
    # },
    # {
    #     'location':'SYRACUSE',
    #     'IP':'69.205.178.66',
    #     'probe_hostname':'ESYRNYAW-TL-SURV-ANY-0004A'
    # },
    # {
    #     'location':'SYRACUSE',
    #     'IP':'69.205.178.68',
    #     'probe_hostname':'ESYRNYAW-TL-SURV-ANY-0004A.'
    # },
    # {
    #     'location':'SYRACUSE',
    #     'IP':'69.205.178.60',
    #     'probe_hostname':'ESYRNYAW-TL-SURV-ANY-0004A..'
    # },
    # {
    #     'location':'SYRACUSE',
    #     'IP':'69.205.178.67',
    #     'probe_hostname':'ESYRNYAW-TL-SURV-ANY-0004B'
    # },
    # {
    #     'location':'SYRACUSE',
    #     'IP':'69.205.178.69',
    #     'probe_hostname':'ESYRNYAW-TL-SURV-ANY-0004B.'
    # },
    # {
    #     'location':'SYRACUSE',
    #     'IP':'69.205.178.61',
    #     'probe_hostname':'ESYRNYAW-TL-SURV-ANY-0004B..'
    # },
    # {
    #     'location':'SYRACUSE',
    #     'IP':'69.205.178.70',
    #     'probe_hostname':'ESYRNYAW-TL-SURV-ANY-0005A'
    # },
    # {
    #     'location':'SYRACUSE',
    #     'IP':'69.205.178.72',
    #     'probe_hostname':'ESYRNYAW-TL-SURV-ANY-0005A.'
    # },
    # {
    #     'location':'SYRACUSE',
    #     'IP':'69.205.178.71',
    #     'probe_hostname':'ESYRNYAW-TL-SURV-ANY-0005B'
    # },
    # {
    #     'location':'SYRACUSE',
    #     'IP':'69.205.178.73',
    #     'probe_hostname':'ESYRNYAW-TL-SURV-ANY-0005B.'
    # },
    # {
    #     'location':'SYRACUSE',
    #     'IP':'69.205.178.78',
    #     'probe_hostname':'ESYRNYAW-TL-SURV-ANY-0006A'
    # },
    # {
    #     'location':'SYRACUSE',
    #     'IP':'69.205.178.80',
    #     'probe_hostname':'ESYRNYAW-TL-SURV-ANY-0006A.'
    # },
    # {
    #     'location':'SYRACUSE',
    #     'IP':'69.205.178.79',
    #     'probe_hostname':'ESYRNYAW-TL-SURV-ANY-0006B'
    # },
    # {
    #     'location':'SYRACUSE',
    #     'IP':'69.205.178.81',
    #     'probe_hostname':'ESYRNYAW-TL-SURV-ANY-0006B.'
    # },
    # {
    #     'location':'SYRACUSE',
    #     'IP':'69.205.178.74',
    #     'probe_hostname':'ESYRNYAW-TL-SURV-ANY-0007A'
    # },
    # {
    #     'location':'SYRACUSE',
    #     'IP':'69.205.178.76',
    #     'probe_hostname':'ESYRNYAW-TL-SURV-ANY-0007A.'
    # },
    # {
    #     'location':'SYRACUSE',
    #     'IP':'69.205.178.75',
    #     'probe_hostname':'ESYRNYAW-TL-SURV-ANY-0007B'
    # },
    # {
    #     'location':'SYRACUSE',
    #     'IP':'69.205.178.77',
    #     'probe_hostname':'ESYRNYAW-TL-SURV-ANY-0007B.'
    # },
    # {
    #     'location':'EAU CLAIRE',
    #     'IP':'100.85.40.54',
    #     'probe_hostname':'EUCLWI-TL-SURV-ANY-0001A'
    # },
    # {
    #     'location':'EAU CLAIRE',
    #     'IP':'100.85.40.56',
    #     'probe_hostname':'EUCLWI-TL-SURV-ANY-0001A.'
    # },
    # {
    #     'location':'EAU CLAIRE',
    #     'IP':'100.85.40.55',
    #     'probe_hostname':'EUCLWI-TL-SURV-ANY-0001B'
    # },
    # {
    #     'location':'EAU CLAIRE',
    #     'IP':'100.85.40.57',
    #     'probe_hostname':'EUCLWI-TL-SURV-ANY-0001B.'
    # },
    # {
    #     'location':'NEW YORK',
    #     'IP':'100.84.165.14',
    #     'probe_hostname':'NYMANYFO-TL-SENT-DPI-0001A'
    # },
    # {
    #     'location':'NEW YORK',
    #     'IP':'100.84.165.16',
    #     'probe_hostname':'NYMANYFO-TL-SENT-DPI-0001A.'
    # },
    # {
    #     'location':'NEW YORK',
    #     'IP':'100.84.165.18',
    #     'probe_hostname':'NYMANYFO-TL-SENT-DPI-0001A..'
    # },
    # {
    #     'location':'NEW YORK',
    #     'IP':'100.84.165.20',
    #     'probe_hostname':'NYMANYFO-TL-SENT-DPI-0001A...'
    # },
    # {
    #     'location':'NEW YORK',
    #     'IP':'100.84.165.22',
    #     'probe_hostname':'NYMANYFO-TL-SENT-DPI-0002A'
    # },
    # {
    #     'location':'NEW YORK',
    #     'IP':'100.84.165.24',
    #     'probe_hostname':'NYMANYFO-TL-SENT-DPI-0002A.'
    # },
    # {
    #     'location':'NEW YORK',
    #     'IP':'100.84.165.26',
    #     'probe_hostname':'NYMANYFO-TL-SENT-DPI-0002A..'
    # },
    # {
    #     'location':'NEW YORK',
    #     'IP':'100.84.165.28',
    #     'probe_hostname':'NYMANYFO-TL-SENT-DPI-0002A...'
    # },
    # {
    #     'location':'NEW YORK',
    #     'IP':'100.84.165.4',
    #     'probe_hostname':'NYMANYFO-TL-SURV-AGG-0001A'
    # },
    # {
    #     'location':'NEW YORK',
    #     'IP':'100.84.165.6',
    #     'probe_hostname':'NYMANYFO-TL-SURV-AGG-0001A.'
    # },
    # {
    #     'location':'NEW YORK',
    #     'IP':'100.84.165.8',
    #     'probe_hostname':'NYMANYFO-TL-SURV-AGG-0001A.'
    # },
    # {
    #     'location':'NEW YORK',
    #     'IP':'100.84.165.10',
    #     'probe_hostname':'NYMANYFO-TL-SURV-AGG-0001A...'
    # },
    # {
    #     'location':'NEW YORK',
    #     'IP':'100.84.165.12',
    #     'probe_hostname':'NYMANYFO-TL-SURV-AGG-0001A....'
    # },
    # {
    #     'location':'NEW YORK',
    #     'IP':'100.84.165.5',
    #     'probe_hostname':'NYMANYFO-TL-SURV-AGG-0001B'
    # },
    # {
    #     'location':'NEW YORK',
    #     'IP':'100.84.165.7',
    #     'probe_hostname':'NYMANYFO-TL-SURV-AGG-0001B.'
    # },
    # {
    #     'location':'NEW YORK',
    #     'IP':'100.84.165.9',
    #     'probe_hostname':'NYMANYFO-TL-SURV-AGG-0001B.'
    # },
    # {
    #     'location':'NEW YORK',
    #     'IP':'100.84.165.11',
    #     'probe_hostname':'NYMANYFO-TL-SURV-AGG-0001B...'
    # },
    # {
    #     'location':'NEW YORK',
    #     'IP':'n',
    #     'probe_hostname':'NYMANYFO-TL-SURV-AGG-0001B....'
    # },
    # {
    #     'location':'NEW YORK',
    #     'IP':'100.84.165.30',
    #     'probe_hostname':'NYMANYFO-TL-SURV-ANY-0001A'
    # },
    # {
    #     'location':'NEW YORK',
    #     'IP':'100.84.165.32',
    #     'probe_hostname':'NYMANYFO-TL-SURV-ANY-0001A.'
    # },
    # {
    #     'location':'NEW YORK',
    #     'IP':'100.84.165.34',
    #     'probe_hostname':'NYMANYFO-TL-SURV-ANY-0001A..'
    # },
    # {
    #     'location':'NEW YORK',
    #     'IP':'100.84.165.31',
    #     'probe_hostname':'NYMANYFO-TL-SURV-ANY-0001B'
    # },
    # {
    #     'location':'NEW YORK',
    #     'IP':'100.84.165.33',
    #     'probe_hostname':'NYMANYFO-TL-SURV-ANY-0001B.'
    # },
    # {
    #     'location':'NEW YORK',
    #     'IP':'100.84.165.35',
    #     'probe_hostname':'NYMANYFO-TL-SURV-ANY-0001B..'
    # },
    # {
    #     'location':'NEW YORK',
    #     'IP':'100.84.165.36',
    #     'probe_hostname':'NYMANYFO-TL-SURV-ANY-0002A'
    # },
    # {
    #     'location':'NEW YORK',
    #     'IP':'100.84.165.38',
    #     'probe_hostname':'NYMANYFO-TL-SURV-ANY-0002A.'
    # },
    # {
    #     'location':'NEW YORK',
    #     'IP':'100.84.165.40',
    #     'probe_hostname':'NYMANYFO-TL-SURV-ANY-0002A..'
    # },
    # {
    #     'location':'NEW YORK',
    #     'IP':'100.84.165.37',
    #     'probe_hostname':'NYMANYFO-TL-SURV-ANY-0002B'
    # },
    # {
    #     'location':'NEW YORK',
    #     'IP':'100.84.165.39',
    #     'probe_hostname':'NYMANYFO-TL-SURV-ANY-0002B.'
    # },
    # {
    #     'location':'NEW YORK',
    #     'IP':'100.84.165.41',
    #     'probe_hostname':'NYMANYFO-TL-SURV-ANY-0002B..'
    # },
    # {
    #     'location':'NEW YORK',
    #     'IP':'100.84.165.44',
    #     'probe_hostname':'NYMANYFO-TL-SURV-ANY-0003A'
    # },
    # {
    #     'location':'NEW YORK',
    #     'IP':'100.84.165.46',
    #     'probe_hostname':'NYMANYFO-TL-SURV-ANY-0003A.'
    # },
    # {
    #     'location':'NEW YORK',
    #     'IP':'100.84.165.42',
    #     'probe_hostname':'NYMANYFO-TL-SURV-ANY-0003A..'
    # },
    # {
    #     'location':'NEW YORK',
    #     'IP':'100.84.165.45',
    #     'probe_hostname':'NYMANYFO-TL-SURV-ANY-0003B'
    # },
    # {
    #     'location':'NEW YORK',
    #     'IP':'100.84.165.47',
    #     'probe_hostname':'NYMANYFO-TL-SURV-ANY-0003B.'
    # },
    # {
    #     'location':'NEW YORK',
    #     'IP':'100.84.165.43',
    #     'probe_hostname':'NYMANYFO-TL-SURV-ANY-0003B..'
    # },
    # {
    #     'location':'NEW YORK',
    #     'IP':'100.84.165.15',
    #     'probe_hostname':'NYMANYFO-TL-SURV-DPI-0001B'
    # },
    # {
    #     'location':'NEW YORK',
    #     'IP':'100.84.165.17',
    #     'probe_hostname':'NYMANYFO-TL-SURV-DPI-0001B.'
    # },
    # {
    #     'location':'NEW YORK',
    #     'IP':'100.84.165.19',
    #     'probe_hostname':'NYMANYFO-TL-SURV-DPI-0001B..'
    # },
    # {
    #     'location':'NEW YORK',
    #     'IP':'100.84.165.21',
    #     'probe_hostname':'NYMANYFO-TL-SURV-DPI-0001B...'
    # },
    # {
    #     'location':'NEW YORK',
    #     'IP':'100.84.165.23',
    #     'probe_hostname':'NYMANYFO-TL-SURV-DPI-0002B'
    # },
    # {
    #     'location':'NEW YORK',
    #     'IP':'100.84.165.25',
    #     'probe_hostname':'NYMANYFO-TL-SURV-DPI-0002B.'
    # },
    # {
    #     'location':'NEW YORK',
    #     'IP':'100.84.165.27',
    #     'probe_hostname':'NYMANYFO-TL-SURV-DPI-0002B..'
    # },
    # {
    #     'location':'NEW YORK',
    #     'IP':'100.84.165.29',
    #     'probe_hostname':'NYMANYFO-TL-SURV-DPI-0002B...'
    # },
    # {
    #     'location':'OLIVETTE',
    #     'IP':'100.85.127.158',
    #     'probe_hostname':'OLVEMO-TL-SURV-ANY-0001A'
    # },
    # {
    #     'location':'OLIVETTE',
    #     'IP':'100.85.127.160',
    #     'probe_hostname':'OLVEMO-TL-SURV-ANY-0001A.'
    # },
    # {
    #     'location':'OLIVETTE',
    #     'IP':'100.85.127.159',
    #     'probe_hostname':'OLVEMO-TL-SURV-ANY-0001B'
    # },
    # {
    #     'location':'OLIVETTE',
    #     'IP':'100.85.127.161',
    #     'probe_hostname':'OLVEMO-TL-SURV-ANY-0001B.'
    # },
    # {
    #     'location':'OLIVETTE',
    #     'IP':'100.85.127.162',
    #     'probe_hostname':'OLVEMO-TL-SURV-ANY-0002A'
    # },
    # {
    #     'location':'OLIVETTE',
    #     'IP':'100.85.127.164',
    #     'probe_hostname':'OLVEMO-TL-SURV-ANY-0002A.'
    # },
    # {
    #     'location':'OLIVETTE',
    #     'IP':'100.85.127.163',
    #     'probe_hostname':'OLVEMO-TL-SURV-ANY-0002B'
    # },
    # {
    #     'location':'OLIVETTE',
    #     'IP':'100.85.127.165',
    #     'probe_hostname':'OLVEMO-TL-SURV-ANY-0002B.'
    # },
    # {
    #     'location':'SUGAR HILL',
    #     'IP':'100.85.120.82',
    #     'probe_hostname':'SGHLGA-TL-SURV-ANY-0001A'
    # },
    # {
    #     'location':'SUGAR HILL',
    #     'IP':'100.85.120.84',
    #     'probe_hostname':'SGHLGA-TL-SURV-ANY-0001A.'
    # },
    # {
    #     'location':'SUGAR HILL',
    #     'IP':'100.85.120.83',
    #     'probe_hostname':'SGHLGA-TL-SURV-ANY-0001B'
    # },
    # {
    #     'location':'SUGAR HILL',
    #     'IP':'100.85.120.85',
    #     'probe_hostname':'SGHLGA-TL-SURV-ANY-0001B.'
    # },
    # {
    #     'location':'SUGAR HILL',
    #     'IP':'100.85.120.86',
    #     'probe_hostname':'SGHLGA-TL-SURV-ANY-0002A'
    # },
    # {
    #     'location':'SUGAR HILL',
    #     'IP':'100.85.120.88',
    #     'probe_hostname':'SGHLGA-TL-SURV-ANY-0002A.'
    # },
    # {
    #     'location':'SUGAR HILL',
    #     'IP':'100.85.120.87',
    #     'probe_hostname':'SGHLGA-TL-SURV-ANY-0002B'
    # },
    # {
    #     'location':'SUGAR HILL',
    #     'IP':'100.85.120.89',
    #     'probe_hostname':'SGHLGA-TL-SURV-ANY-0002B.'
    # },
    # {
    #     'location':'SAN DIEGO',
    #     'IP':'100.85.94.90',
    #     'probe_hostname':'SNDGCAAX-TL-SURV-ANY-0001A'
    # },
    # {
    #     'location':'SAN DIEGO',
    #     'IP':'100.85.94.92',
    #     'probe_hostname':'SNDGCAAX-TL-SURV-ANY-0001A.'
    # },
    # {
    #     'location':'SAN DIEGO',
    #     'IP':'100.85.94.94',
    #     'probe_hostname':'SNDGCAAX-TL-SURV-ANY-0001A..'
    # },
    # {
    #     'location':'SAN DIEGO',
    #     'IP':'100.85.94.96',
    #     'probe_hostname':'SNDGCAAX-TL-SURV-ANY-0001A...'
    # },
    # {
    #     'location':'SAN DIEGO',
    #     'IP':'100.85.94.98',
    #     'probe_hostname':'SNDGCAAX-TL-SURV-ANY-0001A....'
    # },
    # {
    #     'location':'SAN DIEGO',
    #     'IP':'100.85.94.91',
    #     'probe_hostname':'SNDGCAAX-TL-SURV-ANY-0001B'
    # },
    # {
    #     'location':'SAN DIEGO',
    #     'IP':'100.85.94.93',
    #     'probe_hostname':'SNDGCAAX-TL-SURV-ANY-0001B.'
    # },
    # {
    #     'location':'SAN DIEGO',
    #     'IP':'100.85.94.95',
    #     'probe_hostname':'SNDGCAAX-TL-SURV-ANY-0001B..'
    # },
    # {
    #     'location':'SAN DIEGO',
    #     'IP':'100.85.94.97',
    #     'probe_hostname':'SNDGCAAX-TL-SURV-ANY-0001B...'
    # },
    # {
    #     'location':'SAN DIEGO',
    #     'IP':'100.85.94.99',
    #     'probe_hostname':'SNDGCAAX-TL-SURV-ANY-0001B....'
    # },
    # {
    #     'location':'SAN DIEGO',
    #     'IP':'100.85.94.100',
    #     'probe_hostname':'SNDGCAAX-TL-SURV-ANY-0002A'
    # },
    # {
    #     'location':'SAN DIEGO',
    #     'IP':'100.85.94.102',
    #     'probe_hostname':'SNDGCAAX-TL-SURV-ANY-0002A.'
    # },
    # {
    #     'location':'SAN DIEGO',
    #     'IP':'100.85.94.104',
    #     'probe_hostname':'SNDGCAAX-TL-SURV-ANY-0002A..'
    # },
    # {
    #     'location':'SAN DIEGO',
    #     'IP':'100.85.94.106',
    #     'probe_hostname':'SNDGCAAX-TL-SURV-ANY-0002A...'
    # },
    # {
    #     'location':'SAN DIEGO',
    #     'IP':'100.85.94.108',
    #     'probe_hostname':'SNDGCAAX-TL-SURV-ANY-0002A....'
    # },
    # {
    #     'location':'SAN DIEGO',
    #     'IP':'100.85.94.101',
    #     'probe_hostname':'SNDGCAAX-TL-SURV-ANY-0002B'
    # },
    # {
    #     'location':'SAN DIEGO',
    #     'IP':'100.85.94.103',
    #     'probe_hostname':'SNDGCAAX-TL-SURV-ANY-0002B.'
    # },
    # {
    #     'location':'SAN DIEGO',
    #     'IP':'100.85.94.105',
    #     'probe_hostname':'SNDGCAAX-TL-SURV-ANY-0002B..'
    # },
    # {
    #     'location':'SAN DIEGO',
    #     'IP':'100.85.94.107',
    #     'probe_hostname':'SNDGCAAX-TL-SURV-ANY-0002B...'
    # },
    # {
    #     'location':'SAN DIEGO',
    #     'IP':'100.85.94.109',
    #     'probe_hostname':'SNDGCAAX-TL-SURV-ANY-0002B....'
    # },
    # {
    #     'location':'SAN DIEGO',
    #     'IP':'100.85.94.120',
    #     'probe_hostname':'SNDGCAAX-TL-SURV-ANY-0003A'
    # },
    # {
    #     'location':'SAN DIEGO',
    #     'IP':'100.85.94.122',
    #     'probe_hostname':'SNDGCAAX-TL-SURV-ANY-0003A.'
    # },
    # {
    #     'location':'SAN DIEGO',
    #     'IP':'100.85.94.121',
    #     'probe_hostname':'SNDGCAAX-TL-SURV-ANY-0003B'
    # },
    # {
    #     'location':'SAN DIEGO',
    #     'IP':'100.85.94.123',
    #     'probe_hostname':'SNDGCAAX-TL-SURV-ANY-0003B.'
    # },
    # {
    #     'location':'SAN DIEGO',
    #     'IP':'100.85.94.124',
    #     'probe_hostname':'SNDGCAAX-TL-SURV-ANY-0004A'
    # },
    # {
    #     'location':'SAN DIEGO',
    #     'IP':'100.85.94.126',
    #     'probe_hostname':'SNDGCAAX-TL-SURV-ANY-0004A.'
    # },
    # {
    #     'location':'SAN DIEGO',
    #     'IP':'100.85.94.125',
    #     'probe_hostname':'SNDGCAAX-TL-SURV-ANY-0004B'
    # },
    # {
    #     'location':'SAN DIEGO',
    #     'IP':'100.85.94.127',
    #     'probe_hostname':'SNDGCAAX-TL-SURV-ANY-0004B.'
    # },
    # {
    #     'location':'SAN DIEGO',
    #     'IP':'100.85.94.110',
    #     'probe_hostname':'SNDGCAAX-TL-SURV-ANY-0009A'
    # },
    # {
    #     'location':'SAN DIEGO',
    #     'IP':'100.85.94.112',
    #     'probe_hostname':'SNDGCAAX-TL-SURV-ANY-0009A.'
    # },
    # {
    #     'location':'SAN DIEGO',
    #     'IP':'100.85.94.114',
    #     'probe_hostname':'SNDGCAAX-TL-SURV-ANY-0009A..'
    # },
    # {
    #     'location':'SAN DIEGO',
    #     'IP':'100.85.94.116',
    #     'probe_hostname':'SNDGCAAX-TL-SURV-ANY-0009A...'
    # },
    # {
    #     'location':'SAN DIEGO',
    #     'IP':'100.85.94.118',
    #     'probe_hostname':'SNDGCAAX-TL-SURV-ANY-0009A....'
    # },
    # {
    #     'location':'SAN DIEGO',
    #     'IP':'100.85.94.111',
    #     'probe_hostname':'SNDGCAAX-TL-SURV-ANY-0009B'
    # },
    # {
    #     'location':'SAN DIEGO',
    #     'IP':'100.85.94.113',
    #     'probe_hostname':'SNDGCAAX-TL-SURV-ANY-0009B.'
    # },
    # {
    #     'location':'SAN DIEGO',
    #     'IP':'100.85.94.115',
    #     'probe_hostname':'SNDGCAAX-TL-SURV-ANY-0009B..'
    # },
    # {
    #     'location':'SAN DIEGO',
    #     'IP':'100.85.94.117',
    #     'probe_hostname':'SNDGCAAX-TL-SURV-ANY-0009B...'
    # },
    # {
    #     'location':'SAN DIEGO',
    #     'IP':'100.85.94.119',
    #     'probe_hostname':'SNDGCAAX-TL-SURV-ANY-0009B....'
    # },
    # {
    #     'location':'SAN LUIS OBISPO',
    #     'IP':'100.85.46.208',
    #     'probe_hostname':'SNLOCA-TL-SURV-ANY-0001A'
    # },
    # {
    #     'location':'SAN LUIS OBISPO',
    #     'IP':'100.85.46.210',
    #     'probe_hostname':'SNLOCA-TL-SURV-ANY-0001A.'
    # },
    # {
    #     'location':'SAN LUIS OBISPO',
    #     'IP':'100.85.46.209',
    #     'probe_hostname':'SNLOCA-TL-SURV-ANY-0001B'
    # },
    # {
    #     'location':'SAN LUIS OBISPO',
    #     'IP':'100.85.46.211',
    #     'probe_hostname':'SNLOCA-TL-SURV-ANY-0001B.'
    # },
    # {
    #     'location':'TAMPA 20',
    #     'IP':'100.85.105.168',
    #     'probe_hostname':'TAMQFLPM-TL-SURV-ANY-0001A'
    # },
    # {
    #     'location':'TAMPA 20',
    #     'IP':'100.85.105.164',
    #     'probe_hostname':'TAMQFLPM-TL-SURV-ANY-0001A.'
    # },
    # {
    #     'location':'TAMPA 20',
    #     'IP':'100.85.105.166',
    #     'probe_hostname':'TAMQFLPM-TL-SURV-ANY-0001A..'
    # },
    # {
    #     'location':'TAMPA 20',
    #     'IP':'100.85.105.169',
    #     'probe_hostname':'TAMQFLPM-TL-SURV-ANY-0001B'
    # },
    # {
    #     'location':'TAMPA 20',
    #     'IP':'100.85.105.165',
    #     'probe_hostname':'TAMQFLPM-TL-SURV-ANY-0001B.'
    # },
    # {
    #     'location':'TAMPA 20',
    #     'IP':'100.85.105.167',
    #     'probe_hostname':'TAMQFLPM-TL-SURV-ANY-0001B..'
    # },
    # {
    #     'location':'TAMPA 20',
    #     'IP':'100.85.105.170',
    #     'probe_hostname':'TAMQFLPM-TL-SURV-ANY-0002A'
    # },
    # {
    #     'location':'TAMPA 20',
    #     'IP':'100.85.105.172',
    #     'probe_hostname':'TAMQFLPM-TL-SURV-ANY-0002A.'
    # },
    # {
    #     'location':'TAMPA 20',
    #     'IP':'100.85.105.174',
    #     'probe_hostname':'TAMQFLPM-TL-SURV-ANY-0002A..'
    # },
    # {
    #     'location':'TAMPA 20',
    #     'IP':'100.85.105.171',
    #     'probe_hostname':'TAMQFLPM-TL-SURV-ANY-0002B'
    # },
    # {
    #     'location':'TAMPA 20',
    #     'IP':'100.85.105.173',
    #     'probe_hostname':'TAMQFLPM-TL-SURV-ANY-0002B.'
    # },
    # {
    #     'location':'TAMPA 20',
    #     'IP':'100.85.105.175',
    #     'probe_hostname':'TAMQFLPM-TL-SURV-ANY-0002B..'
    # },
    # {
    #     'location':'TAMPA 20',
    #     'IP':'100.85.105.176',
    #     'probe_hostname':'TAMQFLPM-TL-SURV-ANY-0003A'
    # },
    # {
    #     'location':'TAMPA 20',
    #     'IP':'100.85.105.178',
    #     'probe_hostname':'TAMQFLPM-TL-SURV-ANY-0003A.'
    # },
    # {
    #     'location':'TAMPA 20',
    #     'IP':'100.85.105.177',
    #     'probe_hostname':'TAMQFLPM-TL-SURV-ANY-0003B'
    # },
    # {
    #     'location':'TAMPA 20',
    #     'IP':'100.85.105.179',
    #     'probe_hostname':'TAMQFLPM-TL-SURV-ANY-0003B.'
    # }

]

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

    for vDCM in vDCM_data:
        # Execute SQL query
        query = "SELECT data FROM eb_device_data LEFT OUTER JOIN eb_devices on device_id = eb_device_data.dd_deviceid, " \
        "jsonb_array_elements(dd_json->'device_data'->'Mux Data') as data WHERE device_modelid = 26 and device_ip='" + vDCM['IP'] + "' and dd_json is not null;"
        
        cursor.execute(query)

        # Fetch all rows for the query_result
        query_result = cursor.fetchall()

        print(vDCM['IP'])
        # last_vDCM = vDCM
        for row in query_result:
            # print(row[0]['Output Service Name'])
            print(row[0]['Input Source IP'] + '_' + row[0]['Input Mcast IP'])
            # print(row[0])
            # exit()
            # service_list.append(row[0]['Output Service Name'])
            service_list.append(row[0]['Input Source IP'] + '_' + row[0]['Input Mcast IP'])

        if count == 0:
            # df = pd.DataFrame({last_vDCM:pd.Series(service_list), "GLR-IND-MP4-VDCM-01B":pd.Series(service_list)})
            with pd.ExcelWriter('c:\\Users\\P3220514\\OneDrive - Charter Communications\\Desktop\\python\\pandas_to_excel.xlsx') as writer:  
                df = pd.DataFrame({vDCM['IP']:pd.Series(service_list)})
                # name = str(vDCM)
                df.to_excel(writer, index=False, sheet_name=str(vDCM['probe_hostname']))

            count += 1
        else:
            # df["GLR-IND-MP4-VDCM-01B"] = [pd.Series(service_list)]
            # df["last_vDCM"] = [pd.Series(service_list)]
            # continue
            # df.to_excel('c:\\Users\\P3220514\\OneDrive - Charter Communications\\Desktop\\python\\pandas_to_excel.xlsx', index=False, sheet_name=sheet)
            with pd.ExcelWriter('c:\\Users\\P3220514\\OneDrive - Charter Communications\\Desktop\\python\\pandas_to_excel.xlsx', mode='a') as writer: 
                df = pd.DataFrame({vDCM['IP']:pd.Series(service_list)})
                df.to_excel(writer, index=False, sheet_name=str(vDCM['probe_hostname']))
        service_list = []
except psycopg2.Error as e:
    print(f"Error: {e}")
finally:
    # Close the connection
    if cursor:
        cursor.close()
    if connection:
        connection.close()

        
# df = pd.DataFrame({last_vDCM:service_list, "GLR-IND-MP4-VDCM-01B":service_list})
# df['']

sheet = 'ALLENDALE'

# print("LAST VDCM " + last_vDCM)
print(df)
# df.to_excel('c:\\Users\\P3220514\\OneDrive - Charter Communications\\Desktop\\python\\pandas_to_excel.xlsx', index=False, sheet_name=sheet)