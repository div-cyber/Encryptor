import time 
ct=time.strftime("%H")
print(ct)

if ct >"4" and ct < "12":
  print("good morning")
  
elif ct>"12" and ct<"18":
  print("good afternoon")
  
elif ct <"18" and ct>"20":
  print("good evening")
  
else:
  print("good night")