questions=[
    "What is the capital of Nepal?",
    "Which language is used to write Python?",
    "Who is known as the father of computer?",
    "Which is the smallest prime number?"
]

option=[
    ["A. Kathmandu", "B. Pokhara", "C. Lalitpur", "D. Biratnagar"],
    ["A. English", "B. Python", "C. C", "D. Java"],
    ["A. Charles Babbage", "B. Alan Turing", "C. Bill Gates", "D. Steve Jobs"],
    ["A. 0", "B. 1", "C. 2", "D. 3"]
]

answers=['A','A','A','C']

price=[1000,5000,10000,20000]

print("!!!welcome to Kon Banega Crorepati!!!\n")

for i in range(len(questions)):
  print(i+1,":",questions[i])
  for o in option[i]:
    print(o)
    
  ans=input("lock your option for verification:").strip().upper()
  if ans==answers[i]:
    print(f"you have won {price[i]}")
  else:
    print("wrong answer....")
    print(f"you can take {price[i-1] if i>0 else 0}")
    break
else:
    print("🎉 Congratulations! You answered all questions correctly and won Rs.50,000 🎉")