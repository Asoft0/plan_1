
def asoftord1(x) : # make ascii list from string
    k1 = []
    for asoft in list(x):
        k1.append(ord(asoft))
    print("ascii ver : " , k1)
    return k1

def listcomp2(x , y ,mode = int()): # compare 2 list 
    k2 = []
    if mode == 0: # find excess part 
        for i in range( len(x) - len(y) + 1):
            if x[i : i + len(y)] == y:
                for ii in x[i : i + len(y)]:
                    x.remove(ii)
        return x
        
        
    if mode == 1: # find occur's times 
        for i in range( len(x) - len(y) + 1):
            if x[i : i + len(y)] == y:
                for ii in x[i : i + len(y)]:
                    k2.append(ii)
        return k2

def chainlist3(x = int()): # list in list
    
    k3 = [[] for x in range(x)]
    return k3


def syslist4(x = int() ,y = int() ): # list in system !!! warming !!!

    for i in range(x):
        k4 = globals()[f"n{i}"] = []
    
    if y == 0:# nothing
        pass

    if y == 1:# func ~~~~~~~~~~~~~~~~~~~~~~~~~~~ DOWNSTAIR FOR PRINT
        for ii in range(x):
            print(f"n{ii}")

    if y == 2:# func + list
        for iii in range(x):
            print(f"n{iii} = " , k4 )

    return k4



def delivery(x = list(str()) , y = list(str()) , times = int()): # phân bố dữ liệu theo dạng sỉ lẻ, theo địa chỉ
    
    for i in range(times):
        globals()[f"n{i}"] = []
        for ii in y:
            globals()[f"n{i}"].append(ii)
        
    
        print(globals()[f"n{i}"])
        return globals()[f"n{i}"]


def strtoint(n = str(), m = str()):# biến đổi kí tự thành số bằng ascii + tìm từ 0 >> | << -1
    kr = []
    
    q = -1
    p = 0
    lenn = int(len(list(n))/2)# all
    len_n = list(n) # all
    
    kq = []#2
    k = []#2
    
    num1 = []#1 & 2
    num2 = []#1 & 2
    num21 = []
    
    if len(list(n)) % 2 == 0:   #1
    
        for i in range(int(lenn)):
            q += 1
            p -= 1
            num1.append(ord(n[q]) - 48)
            num21.append(ord(n[p]) - 48)
            num2 = num21[::-1]
        
        if m == "list" :
            for o in num1 :
                kr.append(o)
            for oo in num2:
                kr.append(oo)
            return kr
            print(kr)
    
    
    if len(list(n)) % 2 != 0:   #2
        for i_1 in range(lenn + 1):
            q += 1
            kq.append(len_n[q]) # send back ["0", "1" , "2"]
        
        for i_2 in range(lenn):
            p -= 1
            k.append(len_n[p])
            
        kp = k[::-1] # ["3" , "4"]
        
        
        for i_3 in kq:
            num1.append(ord(i_3) - 48)
        
        
        for i_4 in kp:
            num2.append(ord(i_4) - 48)
        
        if m == "list" :
            for o in num1 :
                kr.append(o)
            for oo in num2:
                kr.append(oo)
            return kr
            print(kr)
            
    if m == "" :
        print(num1 ,"\n" , num2)
    return num1 , num2 


# bài toán có sẳn trước các list thì làm sao để phân bố lẽ và sỉ vào 

def delivery(data = [] , address = [] or int(), u = [] , mode = list() or str() or int(),l = str() ): # for independent gr 
     # for chainlist
    n = -1
    m = -1
    if l == "chainlist":
        if address == 0:
            
            if mode == 1:
                
                for i_0 in range(len(data)):
                    u[i_0].append(data[i_0])
                print(u)
    
                return u
            
            if mode == 2:
                
                for i_1 in range(len(u)):
                    n += 1 
                    m += 1
                    if m == len(data):
                        m = 0
                    u[n].append(data[m])
                print(u) 
    
                return u
        else:
            if mode == 3:
                for i in range(len(address)):
                    n += 1
                    m += 1
                    
                    if n == len(data):
                        n = 0
                    
                    u[address[m]].append(data[n])
                print(u)
    
                return u
        
# for syslist __________________________________________________________________
    if l == "syslist":
        if mode == "" : # str()
            
            for i_0 in range(max(address) + 1):
                
                n +=1
                m +=1
                
                globals()[f"n{n}"].append(data[m])  
                print(globals()[f"n{n}"])
                
            return globals()[f"n{n}"]
        if mode == data[::-1]: # list()
            n = -1
            m = 0
            for i_0 in range(max(address) + 1):
            
                n +=1
                m -=1
                
                globals()[f"n{n}"].append(data[m])  
                print(globals()[f"n{n}"])
                
            
            return globals()[f"n{n}"]

# tuple make var __________________________________________________________________





