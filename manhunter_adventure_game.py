# Author: kamokgelo ashley
# Date: 2026/2/7
# Description: Manhunter Adventure Game - original work


print('welcome to MAN_HUNTER adventure game')
print('before you start please know this, you should choose options based on how they are provided to you')
print('if an option provided is in capital letters your input must also be in capital letters')
print()
print()
def hiding_game(name):
    if name=="start":
        return input(f'ok {name} you are holding a mini gun with 3 bullets and bieng chased by wolves and you have two options:\nA) RUN\nB) shoot the wolves\n')
    
    elif name=='A':
        return input('you are now bieng chased by wolves and you are running slow but there is a neglected bike infront of you, you have two options:\nC) steal the bike and use it to run away from the wolves\nD)continue on running on foot\n')
    elif name=='C':
        return 'you took the bike and you are now escaping from the wolves using the bike\ncongratulations you won the wolf race'
    elif name=='D':
        return 'you continued on running on foot and the woLves caught up to you and ate you alive\nGAME OVER!'
    elif name=='B':
        return 'you shot the wolves an ran out of bulletS and some of the wolves ate you alive, GAME OVER!'

txt1=hiding_game(name='start')
if txt1=='A':
   txt2=hiding_game(name='A')
   print(txt2)
   if txt2=='C':
    txt4=hiding_game(name='C')
    print(txt4)
   elif txt2=="D":
    txt5=hiding_game(name='D')
    print(txt5)
elif txt1=='B':
    txt3=hiding_game(name='B')
    print(txt3)
    




    
    
    
    

