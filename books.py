discount = "0: ==COMPLETE SET=="

title1 = "1: - Harry Potter and the Philosopher’s Stone"
autho1 = "J.K. Rowling "
Year1  = " Release Year: 1997"
a = 950

title2 = "2: - Harry Potter and the Chamber of Secrets"
autho2 = " J.K. Rowling"
Year2  = " Release Year: 1998"
b = 950

title3 = "3: - Harry Potter and the Prisoner of Azkaban"
autho3 = " J.K. Rowling"
Year3  = "Release Year: 1999"
c = 950

title4 = "4: - Harry Potter and the Goblet of Fire"
autho4 = "J.K. Rowling"
Year4  = "Release Year: 2000"
d = 1000

title5 = "5: - Harry Potter and the Order of the Phoenix"
autho5 = "J.K. Rowling"
Year5  = "Release Year: 2003"
e = 1000

title6 = "6: - Harry Potter and the Half-Blood Prince"
autho6 = "J.K. Rowling"
Year6  = "Release Year: 2005"
f = 1000

title7 = "7: - Harry Potter and the Deathly Hallows "
autho7 = "J.K. Rowling"
Year7  = "Release Year: 2007"
g = 1000

books =(      discount,
        title1,autho1,Year1,a,
        
         title2,autho2,Year2,b,

         title3,autho3,Year3,c,

         title4,autho4,Year4,d,

         title5,autho5,Year5,e,

         title6,autho6,Year6,f,

         title7,autho7,Year7,g)
for i in books:
    print(i)
books =  input("Please select a book to begin:")
if books < discount:
    def discount(price,percent=10):
     return price - (price*percent /25)

    print("           ✨Thank you for choosing the full set!           " )
    print("     Your discount has been applied. Enjoy your purchase! " )
    print(discount(6850)) 
    print(input(" Discounted total[4110.0]" \
                "  Pay now :"))
    
elif  books < title1:
    print(title1,
          autho1,
          Year1,
          "price:",a,input(" Pay now :"))
elif books < title2:
    print(title2,
          autho2,
          Year2,
          "price:",b,input(" Pay now :"))
elif books < title3:
    print(title3,
          autho3,
          Year3,
          "price:",c,input(" Pay now :"))
elif books < title4:
    print(title4,
          autho4,
          Year4,
          "price:",d,input(" Pay now :"))
elif books < title5:
    print(title5,
          autho5,
          Year5,
          "price:",e,input(" Pay now :"))
elif books < title6:
    print(title6,
          autho6,
          Year6,
          "price:",f,input(" Pay now :"))
elif books < title7:
    print(title7,
          autho7,
          Year7,
          "price:",g,input(" Pay now :"))