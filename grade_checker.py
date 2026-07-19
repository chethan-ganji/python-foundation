print("Grader_checker!")
name = input("Enter your name:")
id = int(input("Enter your Mule id:"))
if(id!= 0) :
    m1 = int(input("Enter m1:"))
    m2 = int(input("Enter m2:"))
    final = float(m1+m2)/2
    print("Final marks are: "+str(final))
if final >= 14:
    result = True
    print("Result of Exams: PASS ")
else:
    result = False
    print("Result of Exams: FAIL ")

