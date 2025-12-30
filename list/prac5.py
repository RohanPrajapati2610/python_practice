to_do_list=["buy groceries","clean the house","pay bills"]

to_do_list.append("schedule meeting")
to_do_list.append("go for a run")
to_do_list.remove("clean the house")

if "pay bills" in to_do_list:
    print("don't forget to pay the bills")
print("to do list remaining")

for task in to_do_list:
    print(f"-{task}")