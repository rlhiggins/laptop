# Example with dictionary comprehension
keys = ['shid', 'port', 'probe']
values = ['00001', '0', '111.222.220.221']
my_dict = {k: v for k, v in zip(keys, values)}
print(my_dict)