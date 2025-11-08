#1
def HELL_NAH(*args):
    return args
print(1,65,23,53,58,345,45,75,29,95)
#2
def engkattasi(*args): 
    tartiblangan = sorted(args)  
    return tartiblangan[-1]
#4
def ortachasi(son1:int,son2:int,son3:int)->float:
    return (son1+son2+son3)/3
print(ortachasi(23,24,25))
#5
def ggs(**kwargs):
    for key in kwargs.keys():
        print(key)
ggs(ism="saidakmal", familya="makmalov")
#6
def talabahaqida(**kwargs):
    matn="Talaba haqida ma'lumot:\n"
    for kalit, qiymat in kwargs.items():
        matn=f"{kalit}: {qiymat}\n"
    return matn
#7.
natija={}
def bir(*args,**kwargs):
    if args:
        if kwargs.get("yigindi",False):
            natija["yigindi"]=sum(args)
        if kwargs.get("bolish",False):
            natija["bolish"]=sum(args)/len(args)
        return natija
print(bir(1,2,3,4,5,6,7,yigindi=True,bolish=True))
#8. 
def luat(**kwargs):
    return kwargs