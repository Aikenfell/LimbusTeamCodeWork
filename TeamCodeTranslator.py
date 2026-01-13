import gzip
import base64
import math
import AikenTools 
import os
os.chdir(os.path.dirname(__file__))
mydir = os.path.dirname(__file__) or "."

ID_DB_Raw = AikenTools.Loader(os.path.join(mydir,"lc_identity_base.json"))
ID_DB = {}
for entry in ID_DB_Raw:
    ID_DB[entry["pk"]] = " | ".join(entry["fields"]["lang_en"][::-1]).replace("\n"," ")

def teamCodeDecoder(DataArray):
    pass


def teamCodeDecoder(rawCode):
    byteString  = gzip.decompress(base64.b64decode(rawCode))
    stringArray = []
    for Cbyte in byteString:
        stringArray.append(Cbyte)
    # Integer Array Mapping
    # Yi Sang     Offset 0
    # Yi Sang     All Data     | [0:8] 8 Values
    # Yi Sang     ID/Position  | [0:3] 2 Values
    # Yi Sang     Unknown      | [2:8] 6 Values Default To [65, 103, 65, 65, 65, 65]
    # Faung       Offset 8
    # Faung       All Data     | [0:8] 8 Values
    # Faung       ID/Position  | [0:3] 2 Values
    # Faung       Unknown      | [2:8] 6 Values Default To [67, 65, 65, 65, 65, 65]
    # Don Quixote Offset 16
    # Don Quixote All Data     | [0:8] 8 Values
    # Don Quixote ID/Position  | [0:3] 2 Values
    # Don Quixote Unknown      | [2:8] 6 Values Default To [73, 65, 65, 65, 65, 65]
    # Ryoshu      Offset 24
    # Ryoshu      All Data     | [0:8] 8 Values
    # Ryoshu      ID/Position  | [0:3] 2 Values
    # Ryoshu      Unknown      | [2:8] 6 Values Default To [103, 65, 65, 65, 65, 66]
    # Mersault    Offset 32
    # Mersault    All Data     | [0:8] 8 Values
    # Mersault    ID/Position  | [0:3] 2 Values
    # Mersault    Unknown      | [2:8] 6 Values Default To [103, 65, 65, 65, 65, 66]

    sinnerOffset = 32
    test  = stringArray[sinnerOffset+0:sinnerOffset+2]#
    test2 = stringArray[sinnerOffset+2:sinnerOffset+8]#
    test3 = stringArray[sinnerOffset+0:sinnerOffset+8]#
    test4 = stringArray[sinnerOffset+0:sinnerOffset+16]
    print(test3)
    # Yi Sang Specifically
    SinnerNum = 0
    Offset_01 = (stringArray[0]-65)*4
    BaseID_01 = stringArray[1]
    Position = 0

    if BaseID_01 < 65+16+SinnerNum:
        Position = BaseID_01-65
        BaseID_01 = 0
    elif BaseID_01 < 103+SinnerNum:
        Position = BaseID_01-81
        BaseID_01 = 1
        if Position > 10:
            Position = Position - 6
    elif BaseID_01 < 103+16+SinnerNum:
        Position = BaseID_01-103
        BaseID_01 = 2
    elif BaseID_01 < 119+16+SinnerNum:
        Position = BaseID_01-119
        BaseID_01 = 3
    FullID = Offset_01+BaseID_01
    Sinner_01 = [Position,FullID]

    # Faust Specifically
    SinnerNum = 1
    Offset_02 = (stringArray[8]-65)
    BaseID_02 = stringArray[9]
    Position = 0

    if BaseID_02 < 65+16+SinnerNum:
        Position = (BaseID_02-65)
        BaseID_02 = 0
    elif BaseID_02 < 103+SinnerNum:
        Position = (BaseID_02-65)
        BaseID_02 = 1
    elif BaseID_02 < 103+16+SinnerNum:
        Position = (BaseID_02-65)
        BaseID_02 = 2
    elif BaseID_02 < 119+16+SinnerNum:
        Position = (BaseID_02-65)
        BaseID_02 = 3
    FullID = Offset_02
    if Position > 24:
        Position = Position-6
    Position = Position/4
    Sinner_02 = [Position,math.floor(FullID)]

    # Don Quixote Specifically (Fukin Agony)
    BaseID_03 = stringArray[16]-69
    if BaseID_03 >= 30:
        BaseID_03 = BaseID_03-6
    Position = 0

    if BaseID_03 < 0:
        BaseID_03+=69
    PositionOffset = BaseID_03%4
    FinalID_03 = (BaseID_03//4)+1
    match stringArray[17]:
        case 65:
            BasePosition = 0
        case 81:
            BasePosition = 1
        case 103:
            BasePosition = 2
        case 119:
            BasePosition = 3
    Finalposition = (PositionOffset*3)+(BaseID_03%4)+BasePosition
    Sinner_03 = [Finalposition,FinalID_03]

    # Ryoshu
    SinnerNum = 0
    BaseID_04 = stringArray[24]
    Position_04 = 0

    if BaseID_04 < 65:
        BaseID_04+=75
    if BaseID_04 < 65+16:
        Position_04 = (BaseID_04-65)
        BaseID_04 = 0
    elif BaseID_04 < 103:
        Position_04 = (BaseID_04-81)
        BaseID_04 = 1
        if Position_04 > 15:
            Position_04 = Position_04 - 6
    elif BaseID_04 < 103+16:
        Position_04 = (BaseID_04-103)
        BaseID_04 = 2
    elif BaseID_04 < 119+16:
        Position_04 = (BaseID_04-119)
        BaseID_04 = 3
    FinalID_04 = ((stringArray[23]-65)*4)+BaseID_04
    Sinner_04 = [Position_04,FinalID_04]

    # Mersault
    FinalID_05 = (stringArray[31]-66)+1
    Offset_05 = stringArray[32]
    if Offset_05 > 90:
        Offset_05 -= 6
    Position_05 = (Offset_05-65)//4
    Sinner_05 = [Position_05,FinalID_05]

    # Hong Lu
    BaseID_06 = stringArray[31+8]
    if BaseID_06 > 90:
        BaseID_06 -= 6
    if BaseID_06 < 65:
        BaseID_06 += 69
    match stringArray[32+8]:
        case 65:
            Offset_06 = 0
        case 81:
            Offset_06 = 1
        case 103:
            Offset_06 = 2
        case 119:
            Offset_06 = 3
    Position_06 = ((((BaseID_06-69)%4))*4)+(Offset_06)
    FinalID_06 = (BaseID_06-65)//4
    Sinner_06 = [Position_06,FinalID_06]

    # Heathcliff
    BaseID_07 = stringArray[46]
    Offset_07 = stringArray[47]

    if Offset_07 < 65:
        Offset_07+=75
    if Offset_07 < 65+16:
        Position_07 = (Offset_07-65)
        Offset_07 = 0
    elif Offset_07 < 103:
        Position_07 = (Offset_07-81)
        Offset_07 = 1
        if Position_07 > 15:
            Position_07 = Position_07 - 6
    elif Offset_07 < 103+16:
        Position_07 = (Offset_07-103)
        Offset_07 = 2
    elif Offset_07 < 119+16:
        Position_07 = (Offset_07-119)
        Offset_07 = 3
    FinalID_07 = ((BaseID_07-65)*4)+Offset_07
    Sinner_07 = [Position_07,FinalID_07]


    # Ishmael
    FinalID_08 = (stringArray[54]-66)+1
    Offset_08 = stringArray[55]
    if Offset_08 > 90:
        Offset_08 -= 6
    Position_08 = (Offset_08-65)//4
    Sinner_08 = [Position_08,FinalID_08]

    # Rodion
    BaseID_09 = stringArray[62]
    Offset_09 = stringArray[63]

    if BaseID_09 < 65:
        BaseID_09+=75
    if BaseID_09 > 90:
        BaseID_09 -= 6

    match stringArray[63]:
        case 65:
            Offset_09 = 0
        case 81:
            Offset_09 = 1
        case 103:
            Offset_09 = 2
        case 119:
            Offset_09 = 3
    Position_09 = Offset_09+(((BaseID_09-65)%4)*4)
    FinalID_09 = ((BaseID_09-65)//4)
    Sinner_09 = [Position_09,FinalID_09]

    # Sinclair
    BaseID_11 = stringArray[69]
    Offset_11 = stringArray[70]

    if Offset_11 < 65:
        Offset_11+=75
    if Offset_11 < 65+16:
        Position_11 = (Offset_11-65)
        Offset_11 = 0
    elif Offset_11 < 103:
        Position_11 = (Offset_11-81)
        Offset_11 = 1
        if Position_11 > 15:
            Position_11 = Position_11 - 6
    elif Offset_11 < 103+16:
        Position_11 = (Offset_11-103)
        Offset_11 = 2
    elif Offset_11 < 119+16:
        Position_11 = (Offset_11-119)
        Offset_11 = 3
    FinalID_11 = ((BaseID_11-65)*4)+Offset_11
    Sinner_11 = [Position_11,FinalID_11]

    # Outis
    FinalID_12 = (stringArray[77]-66)+1
    Offset_12 = stringArray[78]
    if Offset_12 > 90:
        Offset_12 -= 6
    Position_12 = (Offset_12-65)//4
    Sinner_12 = [Position_12,FinalID_12]

    # Gregor
    Base_13 = stringArray[85]
    if Base_13 < 65:
        Base_13+=75
    if Base_13 > 90:
        Base_13 -= 6

    FinalID_13 = ((Base_13-69)//4)+1
    match stringArray[86]:
        case 65:
            Offset_13 = 0
        case 81:
            Offset_13 = 1
        case 103:
            Offset_13 = 2
        case 119:
            Offset_13 = 3
    if Offset_13 < 65+16:
        Position_13 = (Base_13-69)%4
    elif Offset_13 < 103:
        Position_13 = (Base_13-103)%4
    elif Offset_13 < 103+16:
        Position_13 = (Base_13-69)%4
    elif Offset_13 < 119+16:
        Position_13 = (Base_13-69)%4

    Position_13 = (Position_13*4)+Offset_13
    Sinner_13 = [Position_13,FinalID_13]


    SinnerList = [Sinner_01,Sinner_02,Sinner_03,Sinner_04,
                  Sinner_05,Sinner_06,Sinner_07,Sinner_08,
                  Sinner_09,Sinner_11,Sinner_12,Sinner_13
                #   Sinner_09,Sinner_10,Sinner_11,Sinner_12
                  ]
    SinnerString = ""
    for sinner, datablob in enumerate(SinnerList):
        SinnerString+= f"Position #{datablob[0]} {ID_DB[10000+datablob[1]+(100*(sinner+1))]} \n"
    return(SinnerString)
    return(f"{Sinner_01} {Sinner_02} {Sinner_03} {Sinner_04} {Sinner_05} {Sinner_06} {Sinner_07} {stringArray[0:11]}")
    return(f"{Sinner_13} {stringArray[69+8+8:74+8+8]}")

if __name__ == "__main__":
    Pos   = "H4sIAAAAAAAACi3MIQ6AMBBE0VvhKma3UDZQSAUJtSAGQzAkvT4rGPkzebqDxIaeGkWIp1hNI/QGG08sWZNcDavnyYAOhC837aMUvLCyJsjhiDPz9iO0aoP/QvgAUiXNXWAAAAA="
    Pos0  = "H4sIAAAAAAAACnMMdEx3BAInR2cQ5ejq6AmmqSLsaGsLANDKykhgAAAA"
    Pos1  = "H4sIAAAAAAAACnMMdEx3BAInR2cQ5ejq6AmmKRMOhAg72toCADhLZG9gAAAA"
    Pos2  = "H4sIAAAAAAAACnMMckx3BAInR2cQ5ejq6AmmAykSTocIO9raAgCzuy+gYAAAAA=="
    Pos3  = "H4sIAAAAAAAACnMMckx3BAInT2cQ5ejq6AmmA6HCjmQJl0OEHW1tATzKP+hgAAAA"
    Pos4  = "H4sIAAAAAAAACnMMckx3BAInT2cQ5eha7gmmA6HCjlBhR1KE3aDCjra2AF/KhdpgAAAA"
    Pos5  = "H4sIAAAAAAAACnMMckx3BAInT2cQ5eha7gmmQ6HCjlBhR4hwIFHCboEQYUdbWwAkD5UoYAAAAA=="
    Pos6  = "H4sIAAAAAAAACnMMckx3BAInT2cQ5eha7gmmQ6HCoVBhR4hwIFTYEa+wWzpE2NHWFgDRtVCCYAAAAA=="
    Pos7  = "H4sIAAAAAAAACnMMckx3BAInT2cQ5eha7gmmQ6HCoRBht3SIcCBU2BGq2hGrsBvUEEdbWwAFXD/FYAAAAA=="
    Pos8  = "H4sIAAAAAAAACnMMckx3BAInT2cQ5eha7gmmQ6HCoRBht3SIcARU2BGq2hEiHIgq7A4VdrS1BQC3M+NPYAAAAA=="
    Pos9  = "H4sIAAAAAAAACnMMckx3BAInT2cQ5eha7gmmQ6HCoRBht3SIcARUOB2q2hEiHAgVdoQIuwdChB1tbQFqq03AYAAAAA=="
    Pos10 = "H4sIAAAAAAAACnMMckx3BAInT2cQ5eha7gmmQ6HCoRBht3SIcARUOB0i7B4IEQ6ECjtChaGqHW1tAcv4bzVgAAAA"
    Pos11 = "H4sIAAAAAAAACnMMckx3BAInT2cQ5eha7gmmQ6HCoRBht3SIcARUOB0i7B4IEU6ECjtChaGGONraAgDqkkY3YAAAAA=="
    Pos12 = "H4sIAAAAAAAACnMMckx3BAInT2cQ5eha7gmmQ6HCoRBht3SIcARUOB0i7B4IEU6EChdDhD0cIcKOtrYA+Btit2AAAAA="
    PositionArray = [ Pos ,Pos0 ,Pos1 ,Pos2 ,Pos3 
                     ,Pos4 ,Pos5 ,Pos6 ,Pos7 
                     ,Pos8 ,Pos9 ,Pos10 ,Pos11 
                     ,Pos12]
    for Position in PositionArray:
        teamCodeDecoder(Position)
        continue
        print(teamCodeDecoder(Position))
    print()
    Iden   = "H4sIAAAAAAAACi3MIQ6AMBBE0VvhKma3UDZQSAUJtSAGQzAkvT4rGPkzebqDxIaeGkWIp1hNI/QGG08sWZNcDavnyYAOhC837aMUvLCyJsjhiDPz9iO0aoP/QvgAUiXNXWAAAAA="
    Iden0  = "H4sIAAAAAAAACnMMdEx3BAInR2cQ5ejq6AmmqSLsaGsLANDKykhgAAAA"
    Iden1  = "H4sIAAAAAAAACnMMdEx3BAInR2cQ5ejq6AmmKRL2hAo72toCABdY0EJgAAAA"
    Iden2  = "H4sIAAAAAAAACnMMdEx3BAInR2cQ5ejq6AmmKRL2hQo72toCAJUrCfJgAAAA"
    Iden3  = "H4sIAAAAAAAACnMMdEx3BAInR2cQ5ejq6AmmKRIOhAo72toCAJl95VZgAAAA"
    Iden4  = "H4sIAAAAAAAACnMMdEx3BAInR2cQ5ejq6AmmKRIOhQo72toCABsOPOZgAAAA"
    Iden5  = "H4sIAAAAAAAACnMMdEx3BAInR2cQ5ejq6AmmKRKOhAo72toCANycJuxgAAAA"
    Iden6  = "H4sIAAAAAAAACnMMdEx3BAInR2cQ5ejq6AmmKRJOhgo72toCAESP4yZgAAAA"
    Iden7  = "H4sIAAAAAAAACnMMdEx3BAInR2cQ5ejq6AmmKRJOhwo72toCAMb8OpZgAAAA"
    Iden8  = "H4sIAAAAAAAACnMMdEx3BAInR2cQ5ejq6AmmKRLOhgo72toCAAFuIJxgAAAA"
    Iden9  = "H4sIAAAAAAAACnMMdEx3BAInR2cQ5ejq6AmmKRLOhwo72toCAIMd+SxgAAAA"
    Iden10 = "H4sIAAAAAAAACnMMdEx3BAInR2cQ5ejq6AmmKRIuhgo72toCAI9LFYhgAAAA"
    Iden11 = "H4sIAAAAAAAACnMMdEx3BAInR2cQ5ejq6AmmKRIuhwo72toCAA04zDhgAAAA"
    Iden12 = "H4sIAAAAAAAACnMMdEx3BAInR2cQ5ejq6AmmKRI2gAo72toCAGE0v8dgAAAA"
    IdentityArray = [ Iden ,Iden0 ,Iden1 ,Iden2 ,Iden3 
                     ,Iden4 ,Iden5 ,Iden6 ,Iden7 
                     ,Iden8 ,Iden9 ,Iden10 ,Iden11 
                     ,Iden12]
    for Identity in IdentityArray:
        # continue
        teamCodeDecoder(Identity)
        # print(teamCodeDecoder(Identity))
    Test = "H4sIAAAAAAAACnMMdEx3BAInR2cQ5ejq6AmmqSLsaGsLANDKykhgAAAA"
    # print(teamCodeDecoder(Test))
