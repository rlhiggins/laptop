import csv


with open('c:\\Users\\P3220514\\OneDrive - Charter Communications\\Desktop\\python\\vDCM_to_probe.csv', 'r', encoding='utf-8-sig') as file:
        csv_reader = csv.reader(file)
        for row in csv_reader:
            # print(str(row))
            # print("\n")
            print("{")
            print("     'location'" + ':' + "'" + str(row[0]) + "'" + ",")
            print("     'IP'" + ':' + "'" + str(row[2]) + "'" + ",")
            print("     'hostname'" + ':' + "'" + str(row[3]) + "'")
            print("},")

