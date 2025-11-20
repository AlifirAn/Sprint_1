time_string = '1h 45m,360s,25m,30m 120s,2h 60s'

time_string = time_string.replace(' ', ',')
time_list = time_string.split(',')
quantity_minutes = 0

for i in range(time_string.count(',') + 1):
    if 'h' in time_list[i]:
        quantity_minutes += int(time_list[i].replace('h', '')) * 60
    elif 'm' in time_list[i]:
        quantity_minutes += int(time_list[i].replace('m', ''))
    elif 's' in time_list[i]:
        quantity_minutes += int(time_list[i].replace('s', '')) / 60

print(quantity_minutes)