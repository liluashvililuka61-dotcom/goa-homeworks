#```1) დაბეჭდეთ 3+2=5 და 2*5=10 ოღნდ 10 და 5 თქვენით კი არ ჩაწეროთ სტრინგის შიგნით ტექსტად არამედ 
#მათემატიკურად გამოთავლევინეთ გამოსახულება პროგრამას, რისთივსაც დაგჭირდბათ fstring. ასევე სტრინგშ 
#გამოიტანეთ my name is და თქვენი სახლელი ოღონდ რომელიც ცლვადშია შენახული```
#name=(luka)
#print(f"3+2={3+2}and 2*5={2*5}")

#```2) მოხმარებელს კითხეთ წინადადება, შემდეგ ჩააწერინეთ ის ასოები რომლის დათვლაც სურს. ამის შემდეგ კი
#  ორმარგი ციკლის მეშვეობით ჯერ განიხილეთ წინადადება და წინადადები თითოეული ასო რომ შეადაროთ ყოველ
#  დასათათვლელ ასოს გამოიყენეთ ორმაგი ციკლით```

sentance = input( "write_sentance:" )
count_letters=("write letters u want to count:")
for symbol in sentance:
    for letter in count_letters:
        if symbol== letter :
            letter_count+=1
            print(f"letter_count: {letter_count}")


city=["gori","zugdidi","tbilisi","qutaisi","samtredia","zestafoni","ozurgeti","qobuleti","qobuleti","borjomi"]


print(city[0])
print(city[1])
print(city[2])
print(city[3])
print(city[4])
print(city[5])
print(city[6])
print(city[7])
print(city[8])
print(city[9])