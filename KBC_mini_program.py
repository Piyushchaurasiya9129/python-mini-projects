
# Method 1 (basic approach - commented out, kept for reference)

'''print ("				😎WELCOME TO KBC🤑")
print()
print("				🛑Question no. 1 🛑👇")
print()
ques1 = ("Who is the PM of India ?  ")
print(ques1)
options = " a. Narendra Modi   b.  Yogi \n c. Amit Shah          d. Rahul Gandhi "
print(options)
ans = input("enter your answer: ")
if(ans == "Narendra Modi" or ans == "a" ):
	print("correct answer")
	print()
	if(ans == "Narendra Modi" or ans == "a" ):
		print("			Congratulations🎉 👏\n			You won ₹7000")
		print()
		print()
else :
	print("wrong answer")
	
	
print("				🛑Question no. 2🛑 👇")
print()	
ques2 = "  How many states in India ? "
print(ques2)
options = " a. 26  b. 29\n c. 28 d. 30"
print (options)
ans = input("enter your answer: ").lower()
if(ans=="28" or ans== "c"):
	print("correct answer")
	print()
	if(ans=="28" or ans== "c"):
		print(" 			Congratulations 🎉👏\n 			You won ₹15,000")
else:
	print("wrong answer")
	
'''	


		#🛑second method 👇 🛑 

# Method 2 (better approach using loops & dictionary) - Final
	
		
import random 
print(" 😎 WELCOME TO KBC 🤑")
questions = [
{
   "question": "Who is the PM of India ?",
   "options": "a. Narendra modi  b. Yogi\nc. Amit Shah d. Rahul Gandhi" ,
   "answer" : "a"
} ,

{
   "question": "How many states in India?",
   "options": "a. 26  b. 29\nc. 28  d.30",
   "answer": "c"
   
} ,

{
   "question": "Where is the capital of India?",
  "options": "a. Mumbai  b. Chennai\nc.Kolkata d. Delhi",
  "answer": "d",
},
{ 
  "question": "India got independent in ? ",
  "options": "a. 1945  b. 1947\nc. 1950 d. 1953",
  "answer": "b"  
}
]

random.shuffle(questions)
money = [ 1000, 7000, 15000, 50000]
for i , q in enumerate(questions):
	print()
	print(f"🛑 Question no. {i+1}🛑")
	print()
	print(q["question"])
	print(q["options"])
	ans = input("Enter your answer: ").lower()
	if ans == q["answer"]:
		print()
		print("correct answer✅")
		print("congratulations🎉 👏")
		print(f"You won ₹{money[i]}")
	else:
		print()
		print("wrong answer❌")
		print(f"correct answer was : {q['answer']}")
		print("better luck next time!")
		break
	

		