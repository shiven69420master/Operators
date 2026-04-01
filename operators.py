tree1=97
tree2=135
tree3=9
tree4=9.54
tree5=198.76
sum=tree1+tree2+tree3+tree4+tree5
average=sum/5
print("The average height of the trees equal to:, \n", average)

Amount= int(input("Enter Your Amount of Withdraw: "))
note_1= Amount//100
note_2= (Amount%100)//50
note_3= ((Amount%100)%50)//10
note_4= (((Amount%100)%50)%10)//5
note_5= ((((Amount%100)%50)%10)%5)//2
note_6= (((((Amount%100)%50)%10)%5)%2)//1
print("Note 1 is: ", note_1)
print("Note 2 is: ", note_2)
print("Note 3 is: ", note_3)
print("Note 4 is: ", note_4)
print("Note 5 is: ", note_5)
print("Note 6 is: ", note_6)