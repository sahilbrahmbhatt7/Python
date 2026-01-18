dict={"name":"sahil","age":20,"email_id":"sahil@gmail.com"}
print(dict)
print(dict["name"])
print(dict["age"])
print(dict["email_id"])
print(dict.keys())
print(dict.values())

    


for key in dict.keys():
  print(f"the dict is a the key  {key}  is {dict[key]}")

  print(dict.items())

  for key,values in dict.items():
  	print(f"the dict key is a  {key} is  {values}")

del dict["name"]
print(dict)





