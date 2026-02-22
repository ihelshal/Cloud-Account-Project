# Cloud Account Project (Python OOP + CLI)

## 📌 About the Project

This project is a simple **cloud account simulator** written in Python.

A user can:

- Add cloud resources (Virtual Machine / Storage)
- List resources
- Remove resources
- Calculate total monthly cost
- Save account to file
- Load account from file

Some parts are already implemented.  
Your task is to **complete the missing features**.

---

## 📁 Files


main.py → program menu (user interaction)
accounts.py → CloudAccount class
cloud_resources.py → resource classes (VM, Storage)


---

## ▶️ Run the Program


python main.py


---

## ✅ What Already Works

- Add Virtual Machine
- Add Storage Bucket
- List resources

---

## 🎯 Your Tasks

### 1️⃣ Add Save & Load (Persistence)

Inside `CloudAccount` in `accounts.py`, implement:

- `save(path)` → saves account to JSON file  
- `load(path)` → loads account from JSON file  

You also need helper functions:

- `_resource_to_dict()` → convert object → dictionary  
- `_dict_to_resource()` → convert dictionary → object  

Each resource must store its type:


"type": "vm"
"type": "storage"


---

### 2️⃣ Complete Menu Options in `main.py`

Add these features:

### ✔ Show total monthly cost


print(f"Total: ${acc.total_monthly_cost():.2f}/mo")


---

### ✔ Remove resource


rid = input("rid to remove: ")
print("Removed." if acc.remove_resource(rid) else "Not found.")


---

### ✔ Save account


acc.save("cloud_account.json")
print("Saved to cloud_account.json")


---

### ✔ Load account


acc = CloudAccount.load("cloud_account.json")
print("Loaded from cloud_account.json")


---

## 📄 Example JSON File


{
    "owner": "Alice",
    "resources": [
        {
            "type": "vm",
            "rid": "vm1",
            "name": "server",
            "vcpus": 2,
            "ram_gb": 8,
            "hours_per_month": 100
        },
        {
            "type": "storage",
            "rid": "st1",
            "name": "files",
            "gb": 200,
            "region": "us-east"
        }
    ]
}


---

## 🧪 Test Your Work

1. Run program  
2. Add VM and Storage  
3. Save account  
4. Exit program  
5. Run again  
6. Load account  
7. List resources → they must appear again  

---

## ✅ Done When

- [ ] Save works  
- [ ] Load works  
- [ ] Remove works  
- [ ] Total cost works  
- [ ] Data reloads correctly  

---

## 🎓 What You Learn

- Python classes & OOP  
- Working with JSON files  
- Command line programs  
- Converting objects to data and back  