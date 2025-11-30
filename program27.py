# Converting time into seconds
hours = int(input("Enter hours: "))             
minutes = int(input("Enter minutes: "))           
seconds = int(input("Enter seconds: "))

#Converting all into seconds
total_seconds = (hours * 3600) + (minutes * 60) + seconds

#Print the results
print("total_seconds = ", total_seconds, "sec")