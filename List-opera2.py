a=["sanskar", "dada", "mauli", "siddharth", "dhanu", 'sahil', 'nagesh', 'sarvesh', "rushi", "sachin", "sonya"]
b=[]

for sum in a[:]:
    total=input(f"Choose in this list '{sum}' (yes or no): ")
    
    if total.lower()=='yes':
        b.append(sum)
        a.remove(sum)
        
print("Final List Is:", b)
print("Remaining in this list:", a)