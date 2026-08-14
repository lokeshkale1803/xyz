question=[
    ["who is the sharukh khan","WWE Wrestler","Actor","Plumber","Mechanic",2]
    ["who is the salman khan","WWE Wrestler","Engineer","Plumber","Actor",4]
    ["who is the Virat Kolhi","Waiter","Engineer","Cricketor","Actor",3]
    ["who is the Pappu Gandhi","Expoter","chor","Nothing","politican",4]
    ["which is Worst Car Brand","maruti","Toyato","Mercedies","Audi",1]
    
          ]
for question in questions:
    print(question[0])
    print(f"a.{question[1]}")
    print(f"b.{question[2]}")
    print(f"c.{question[3]}")
    print(f"d.{question[4]}")
    print(f"e.{question[5]}")
    
    
    # check wheater the answer is correct or not
    
    a=int(input("Enter Your Answer . 1 for a,2 for b,3 for c,4 for d,5 for e"))
    if question