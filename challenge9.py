import copy
def create_inventory():
    return [
        {
            "item":"laptop",
            "details":{"price":50000,"stock":10,"rating":4.5}

        },
        {
            "item":"phone",
            "details":{"price":20000,"stock":25,"rating":4.2}
        },
        {
            "item":"computer",
            "details":{"price":30000,"stock":15,"rating":4.8}
        }
    ]
def apply_discount(data,roll_number):
    n=len(data)
    target=roll_number%n
    for i in range(n):
        if i==target:
            data[i]["details"]["price"]=int(data[i]["details"]["price"]*0.9)
            data[i]["details"]["stock"]-=5
            data[i]["item"]=data[i]["item"]+" (modified)"
def compare_data(backup,current):
    changed=0
    unchanged=0
    for i in range(len(backup)):
        if backup[i]["details"]!=current[i]["details"]:
            print(f"item{i}:original data corrupted due to shallow copy")
            changed=changed+1
        else:
            print(f"item{i}:original data remains safe")
            unchanged=unchanged+1
    return (changed,unchanged)
roll_number=int(input("enter your number"))

original= create_inventory()
backup=copy.deepcopy(original)
shallow_copy=copy.copy(original)
deep_copy=copy.deepcopy(original)
apply_discount(shallow_copy,roll_number)
print("\n oringinal inventory:",original)
print("\nshallow copy result:",shallow_copy)
print("\ndeep copy result:",deep_copy)
summary=compare_data(backup,original)
print(summary)