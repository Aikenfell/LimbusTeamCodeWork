import os
import json
import shutil
import ctypes

os.chdir(os.path.dirname(__file__))
mydir = os.path.dirname(__file__) or "."
Base_Data = os.path.join(mydir, "Base_Data")
Remapped_Data = os.path.join(mydir, "Remapped_Data")
Out_Files = os.path.join(mydir, "Out_Files")


def ranger(base,max):
    ret = []
    for item in range(base,max):
        ret.append(item)
    return ret

def Baseloader(Loc):
    Loc = os.path.join(Base_Data , Loc)
    with open(Loc, encoding='utf-8') as temp:
        NTemp = json.load(temp)
    return(NTemp)

def StageLoader(Loc, Stage ="F"):
    Loc = os.path.join(mydir, "Stage_"+str(Stage) , Loc)
    with open(Loc, encoding='utf-8') as temp:
        NTemp = json.load(temp)
    return(NTemp)

def RMaploader(Loc):
    Loc = os.path.join(Remapped_Data , Loc)
    with open(Loc, encoding='utf-8') as temp:
        NTemp = json.load(temp)
    return(NTemp)

def Outloader(Loc):
    Loc = os.path.join(Out_Files , Loc)
    with open(Loc, encoding='utf-8') as temp:
        NTemp = json.load(temp)
    return(NTemp)

def Loader(Loc,Ob=False):
    with open(Loc, encoding='utf-8') as temp:
        NTemp = json.load(temp)
    return(NTemp)

def TexLoader(filename,stage):
    stage = str(stage)
    Loc = os.path.join(mydir , "Stage_"+stage,filename)
    with open(Loc, 'r', encoding='utf-8') as temp:
        NTemp = temp.readlines()
    temp.close()
    return(NTemp)

def BinLoader(Loc):
    with open(os.path.join("Stage_0" ,Loc), encoding='utf-8') as temp:
        NTemp = json.load(temp)
    return(NTemp)

def DOB(Fil):
    Pack = StageLoader("DO.json","L")
    for item in Pack:
        Fil = Fil.replace(item,Pack[item])
    return(Fil)

def ExC(Loc):
    if os.path.exists(Loc):
        pass
    else:
        os.makedirs(Loc)
    return(Loc)

def ExCI(Loc,Nam):
    if os.path.exists(Loc):
        pass
    else:
        os.makedirs(Loc)
    return(os.path.join(Loc,Nam))

def TexLoader(filename,stage):
    stage = str(stage)
    Loc = os.path.join(mydir , "Stage_"+stage,filename)
    with open(Loc, 'r', encoding='utf-8') as temp:
        NTemp = temp.readlines()
    temp.close()
    return(NTemp)


def timeconv(st):
    FT = []
    H = st//(60*60)
    st = st%(60*60)
    print(st)
    M = st//(60)
    S = st
    #st = st-S
    #M = st//(60)
    #st = st-M
    if H != 0 :
        FT.append(str(H)+" Hour(s)")

    if M != 0 :
        FT.append(str(M)+" Minute(s)")

    if S != 0 :
        FT.append(str(S)+" Second(s)")
    return(" - ".join(FT))

#print(timeconv(54001))

def repla(st):
    # st = st.replace("<color=#FF9999FF>","**")##Pyro Replace

    return st

Lang_EN  = "Poop"
Lang_CHS = "Poop"
def conv(st,lang=Lang_EN):
    st = str(st)
    if st == "3816664530":
        st = "2329553598"
    elif st == "1533656818":
        st = "1818743358"
        
    if st in [""]:
        return ""
    elif st in lang.keys():
        return repla(lang[st])
    else:
        print(st)
        return("")

def econv(st,lang=Lang_EN):
    st = str(st)
        
    if st in [""]:
        return ""
    elif st in ["Rare"]:
        return "3"
    elif st in ["VeryRare"]:
        return "4"
    elif st in ["SuperRare"]:
        return "5"
    elif st in lang.keys():
        Ret = repla(lang[st])
        if Ret == "":
            pass
        else:
            return Ret
    elif "-"+st in lang.keys():
        Ret = repla(lang["-"+st])
        if Ret == "":
            pass
        else:
            return Ret
    if st in Lang_CHS.keys():
        return(Lang_CHS[st])
    elif "-"+st in Lang_CHS.keys():
        return(Lang_CHS["-"+st])
    else:
        print(st)
        return("")

#
def PathExistenceMakeCheck(Loc):
    if os.path.exists(Loc):
        pass
    else:
        os.makedirs(Loc)
    return(Loc)

def FileExistenceMakeCheck(Loc,Nam):
    if os.path.exists(Loc):
        pass
    else:
        os.makedirs(Loc)
    return(os.path.join(Loc,Nam))

def FullExistenceMakeCheck(Loc):
    test = os.path.join("\\".join(Loc[:-1]))
    if os.path.exists(test):
        pass
    else:
        os.makedirs(test)
    return(os.path.join("\\".join(Loc)))

def texhasherdim(tex):
    a = 5381
    b = 5381
    texlen = len(tex)
    for i in range(0, texlen+2):
        a = ord(tex[i]) ^ (33 * a)
        if i + 1 >= texlen:
            break
        b = ord(tex[i+1]) ^ (33 * b)
    return ctypes.c_uint(a + 0x5d588b65 * b).value

def texhashercecilio(tex):
    a = 5381
    b = 5381
    for i in range(0, len(tex), 2):
        a = ord(tex[i]) ^ (33 * a)
        if i + 1 >= len(tex): break
        b = ord(tex[i+1]) ^ (33 * b)
    hash_value = ctypes.c_uint((a + 0x5d588b65 * b) & 0xffffffff).value
    value = hash_value << 1
    if hash_value < 0:
        value |= 1
    return value

def cecelioconv(tex):
    a = 5381
    b = 5381
    for i in range(0, len(tex), 2):
        a = ord(tex[i]) ^ (33 * a)
        if i + 1 >= len(tex): break
        b = ord(tex[i+1]) ^ (33 * b)
    hash_value = ctypes.c_uint((a + 0x5d588b65 * b) & 0xffffffff).value
    value = hash_value << 1
    if hash_value < 0:
        value |= 1
    return econv(value)



def FileCopy(src,dest):


    try:
        shutil.copyfile(src,dest)
        return ["Pass"]
    except:
        print(src +" : Missing")
        return ["Error"]

#print(econv(220160801))
