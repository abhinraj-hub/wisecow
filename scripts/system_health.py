import psutil
from datetime import datetime

cpu = psutil.cpu_percent(interval=1)
memory = psutil.virtual_memory().percent
disk = psutil.disk_usage("/").percent
processes = len(psutil.pids())

print("cpu usage:", cpu)
print("memory usage:", memory)
print("disk usage:", disk)
print("processes running:", processes)

alerts = []

if cpu > 80:
    alerts.append("CPU usage is high: " + str(cpu))
if memory > 80:
    alerts.append("Memory usage is high: " + str(memory))
if disk > 80:
    alerts.append("Disk usage is high: " + str(disk))
if processes > 300:
    alerts.append("Too many processes: " + str(processes))

for a in alerts:
    print("ALERT:", a)
    f = open("health.log", "a")
    f.write(str(datetime.now()) + " " + a + "\n")
    f.close()

if len(alerts) == 0:
    print("system is healthy")