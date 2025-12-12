import os
import json

path = r"C:\Users\HP\Desktop\a_sagirshaik\hand_scan-main\dem.json"
pending_file= "pending.log"


with open(path, "r") as f:
    data = json.load(f)  

with open(pending_file, "w") as out:
    print("----tasks name----")

    for i in data:
        if i["status"] == "pending":
            out.write(i["name"] + "\n")
            print(i["name"]) 

filename = os.path.basename(path)