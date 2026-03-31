#for ციკლი გამოიყენება თანმიმდევრობის იტერაციისთვის (ეს არის სია, tuple, ლექსიკონი, სიმრავლე ან სტრიქონი).
#range() ფუნქცია აბრუნებს რიცხვების თანმიმდევრობას, რომელიც ნაგულისხმევად იწყება 0-დან, იზრდება 1-ით (ნაგულისხმევად) და მთავრდება მითითებულ რიცხვზე.
#nested loop
#"Inner Loop" შესრულდება ერთხელ „Outer Looper“ თითოეული
for i in range(1,6):
    print(i)
colors = ["red", "blue", "green"]
for i in colors:
    print(i)
a = [1, 2, 3, 4, 5]
for i in reversed(a):
    print(i)
list = ["cat", "dog", "fish"]
for i in range(len(list)):
    print(i)