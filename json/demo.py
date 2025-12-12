import os
import json

path = r"C:\Users\HP\Desktop\a_sagirshaik\hand_scan-main\dem.json"


with open(path, "r") as f:
    data = json.load(f)  

print("----pending tasks name----")
for i in data:
    if i["status"] == "pending":
        print(i["name"])
print("----failed tasks name----")
for i in data:    
    if i["status"] == "failed":
        print(i["name"])
print("----running tasks name----")
for i in data:    
    if i["status"] == "running":
        print(i["name"])




filename = os.path.basename(path)
#print("----filename----")
#print(filename)

#print("----data----")
#print(data)

