import pandas as pd

ip = ['100.85.36.66', '100.85.36.67']

list1 = ['100.85.36.66', '5MAX000000_00034_M4H_U_CDC_NTL', 'ABPNEWS000_04961_M4S_U_CDC_NTL', 'AE00000000_00001_M4H_INMA']
list2 = ['100.85.36.67', '5MAX000000_00034_M4H_U_CDC_NTL', 'ABPNEWS000_04961_M4S_U_CDC_NTL', 'AE00000000_00001_M4H_INMA', 'AFRICA0000_05041_M4H_U_CDC_NTL', 'AHC0000000_04833_M4H_U_CDC_NTL', 'AMC0000000_00004_M4H_INMA']

data = {
            list1[0]:pd.Series(list1[1:]),
            list2[0]:pd.Series(list2[1:])
       }

# Create DataFrame
df = pd.DataFrame(data)

# Write to Excel
df.to_excel("c:\\Users\\P3220514\\OneDrive - Charter Communications\\Desktop\\python\\output.xlsx", index=False)

print("Excel file created with differing column lengths: output.xlsx")
