import random 
print("\t ✨🎮  🪨 ROCK, 📃 PAPER AND ✂️ SCISSOR GAME  🎮✨ \t")
print("😮‍💨 How to play this game\nchoose your a option firts\n1)for 🪨  ROCK enter \"r\"\n2)for 📃 PAPER enter \"p\"\n2)for ✂️  SCISSOR enter \"s\"")
cp_score = 0
users_score = 0
for i in range(1,4):
    print(f"\n{i} round start")
    users_choice=input("🫵  Enter your choice here : ").lower()
    users_choiceconvert_dict={"r":"rock","p":"paper","s":"scissor"}
    if users_choice not in users_choiceconvert_dict:
         print("❌ You enter the invalid choice ")
         continue
    users_choiceconvert=users_choiceconvert_dict[users_choice]
    cp=random.choice(["rock","paper","scissor"])
    print(f"😎 Your choice is {users_choiceconvert}")
    print(f"💻 Computers choice is {cp}")
    if(cp==users_choiceconvert):
        print("🤝 This round is tie !")
    elif(cp=="rock" and users_choiceconvert=="scissor"):  
        print("👎 OOPS! lose this round.")
        cp_score+=1  
    elif(cp=="rock" and users_choiceconvert=="paper"):  
        print("👍 NICE ! you win this round.")
        users_score+=1  
    elif(cp=="scissor" and users_choiceconvert=="paper"):  
        print("👎 OOPS! lose this round.") 
        cp_score+=1 
    elif(cp=="scissor" and users_choiceconvert=="rock"):  
        print("👍 NICE ! you win this round.")
        users_score+=1  
    elif(cp=="paper" and users_choiceconvert=="rock"):  
        print("👎 OOPS! lose this round.")
        cp_score+=1  
    elif(cp=="paper" and users_choiceconvert=="scissor"):  
        print("👍 NICE ! you win this round.") 
        users_score+=1
print("\t🔚 GAME IS OVER\t")        
print(f"📊 Final Scores — You: {users_score} | Computer: {cp_score}")
if(cp_score>users_score):
    print("😔 UMM ! You lose the game \n BETTER LUCK NEXT TIME")  
elif(cp_score<users_score):
          print("🎆 WOW! You 🏆 won the game. \n KEEP IT UP") 
else:
     print("🤝 Game get tie")            