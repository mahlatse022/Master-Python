list = [{"name": "Mahlatse", "surname":"Mawasha","age": 25},{"name":"Thembi","surname":"Masia","age":25}]
for item in list:
  for key, value in item.items():
      print(f"{key}: {value}")