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


def teamCodeDecoder(rawCode):
    firstB64level = base64.b64decode(rawCode)
    gzipLevel = gzip.decompress(firstB64level)
    gzipLevelString = format(int.from_bytes(gzipLevel ,byteorder="big") , "032b" )
    byteString  = base64.b64decode(gzipLevel)

    binBite = format(int.from_bytes(byteString ,byteorder="big") , "032b" )
    testCheck = binBite[0:12]
    buffer = 559-len(binBite)
    bufferString = "0"*(buffer)
    binBite = bufferString+binBite
    retString = binBite[0:46] + " " + str(len(binBite))
    # 00001000000100000000000000000000000000000000001000000000010000000000000000000000000000000000
    # 1000000000010000000000000000000000000000000000
    # 1000000000010000000000000000000000000000000000
    # 1000000000010000000000000000000000000000000000
    # 1000000000010000000000000000000000000000000000100000000001000000000000000000000000000000000010000000000100000000000000000000000000000000001000000000010000000000000000000000000000000000100000000001000000000000000000000000000000000010000000000100000000000000000000000000000000001000000000010000000000000000000000000000000000
    SinnerBank = []
    for sinner in list(range(0,12)):
        slotBase=sinner*46
        slotOffset=7
        identityNum = binBite[slotBase:slotBase+slotOffset]
        cleanIdentityNum = int(identityNum,2)

        slotBase=slotBase+slotOffset
        slotOffset=4
        positionNum = binBite[slotBase:slotBase+slotOffset]
        cleanPositionNum = int(positionNum,2)

        slotBase=slotBase+slotOffset
        slotOffset=7
        egoZayinNum = binBite[slotBase:slotBase+slotOffset]
        cleanEgoZayinNum = int(egoZayinNum,2)

        slotBase=slotBase+slotOffset
        slotOffset=7
        egoTethNum = binBite[slotBase:slotBase+slotOffset]
        cleanEgoTethNum = int(egoTethNum,2)

        slotBase=slotBase+slotOffset
        slotOffset=7
        egoHeNum = binBite[slotBase:slotBase+slotOffset]
        cleanEgoHeNum = int(egoHeNum,2)

        slotBase=slotBase+slotOffset
        slotOffset=7
        egoWawNum = binBite[slotBase:slotBase+slotOffset]
        cleanEgoWawNum = int(egoWawNum,2)

        slotBase=slotBase+slotOffset
        slotOffset=7
        egoAlephNum = binBite[slotBase:slotBase+slotOffset]
        cleanEgoAlephNum = int(egoAlephNum,2)

        identityBundle = [
            cleanIdentityNum,
            cleanPositionNum,
            cleanEgoZayinNum,
            cleanEgoTethNum,
            cleanEgoHeNum,
            cleanEgoWawNum,
            cleanEgoAlephNum,                  
         ]
        SinnerBank.append(identityBundle)
        Test = 1
        # print()
    checky = SinnerBank[0]
    SinnerNum = 0
    return(retString)

def buffer7(inputNum):
    binaryString = str(bin(inputNum))
    binaryString = binaryString[2:]
    padding = 8-len(binaryString)
    binaryString = ("0"*padding)+binaryString
    return binaryString
    pass

# Only exists cause im too lazy to mod it for just positions
def buffer3(inputNum):
    binaryString = str(bin(inputNum))
    binaryString = binaryString[2:]
    padding = 4-len(binaryString)
    binaryString = ("0"*padding)+binaryString
    return binaryString
    pass

def bitstring_to_bytes(s):
    v = int(s, 2)
    b = bytearray()
    while v:
        b.append(v & 0xff)
        v >>= 8
    return bytes(b[::-1])


def buffer(inputNum,bufferNum):
    binaryString = str(bin(inputNum))
    binaryString = binaryString[2:]
    padding = bufferNum-len(binaryString)
    binaryString = ("0"*padding)+binaryString
    return binaryString

def teamCodeEncoder(sinnerBank):
    teamCodeRaw = ""
    for sinner in sinnerBank:
        identityNum = buffer(sinner[0],8)
        teamCodeRaw+=identityNum

        positionNum = buffer(sinner[1],4)
        teamCodeRaw+=positionNum

        egoZayinNum = buffer(sinner[2],7)
        teamCodeRaw+=egoZayinNum

        egoTethNum = buffer(sinner[3],7)
        teamCodeRaw+=egoTethNum

        egoHeNum = buffer(sinner[4],7)
        teamCodeRaw+=egoHeNum

        egoWawNum = buffer(sinner[5],7)
        teamCodeRaw+=egoWawNum

        egoAlephNum = buffer(sinner[6],7)
        teamCodeRaw+="000000"

    bufferLen = 560-len(teamCodeRaw)
    bufferVal = "0"*bufferLen
    teamCodeRaw = teamCodeRaw+bufferVal

    b64Encoding1 = base64.b64encode(bitstring_to_bytes(teamCodeRaw))
    gzipping = gzip.compress(b64Encoding1)
    b64Encoding2 = base64.b64encode(gzipping).decode("UTF-8")

    print(b64Encoding2)
    return b64Encoding2

if __name__ == "__main__":

    sinnerBank = [[14,3,1,3,4,5,0],[12,2,1,7,9,0,0],[13,8,1,5,8,9,0],[11,9,1,6,8,9,0],[9,12,1,6,3,8,0],[13,1,1,7,5,8,0],[6,11,5,3,0,0,0],[12,6,9,2,6,5,0],[10,4,9,4,5,8,0],[11,5,1,2,4,8,0],[12,7,1,4,2,6,0],[3,10,2,3,4,9,0]]
    # teamCodeEncoder(sinnerBank)
    "H4sIAAAAAAAACiXKsRnAIAiE0cksfjHJR0FhYeEEjOD6nobm4HEMEk0Mg5oEPj/dnVyKGna+LPGf4knFTpmn+9Fm7bYaWuRvelwoZQMsgn1pYAAAAA=="
    "H4sIAPPBBmoC//N1cSz3BeEQKA3BFUhsIrArKj+EFL3odrmWk2T3qLtH3Y0HAwAUjvTE4AIAAA=="
    Pos   = "H4sIAPPBBmoC//N1cSz3BeEQKA3BFUhsIrArKj+EFL3odrmWk2T3qLtH3Y0HAwAUjvTE4AIAAA=="
    Pos0  = "H4sIAAAAAAAACnMMdEx3BAInR2cQ5ejq6AmmqSLsaGsLANDKykhgAAAA"
    Pos1  = "H4sIAAAAAAAACnMMckx3BAInR2cQ5ejq6AmmA6kh7GhrCwAkyGziYAAAAA=="
    Pos2  = "H4sIAAAAAAAACnMMdkx3BAInR2cQ5ejq6AmmAykSDoQIO9raAgBgSKCjYAAAAA=="
    Pos3  = "H4sIAAAAAAAACnMMcUx3BAInR2cQ5ejq6AmmA8kS9oQKB0KEHW1tAWnkrlxgAAAA"
    Pos4  = "H4sIAAAAAAAACnMMdUx3BAInR2cQ5ejq6AmmA0kSDoEKe0KFAyHCjra2AIzVRfdgAAAA"
    Pos5  = "H4sIAAAAAAAACnMMc0x3BAInR2cQ5ejq6AmmA4kSdoMKh0CFPaGqAyHCjra2ACIkZTBgAAAA"
    Pos6  = "H4sIAAAAAAAACnMMd0x3BAInR2cQ5ejq6AmmA/ELh0KE3aDCIVBhT6jqQIiwo60tAJBTShpgAAAA"
    Pos7  = "H4sIAAAAAAAACnOMcEx3BAInR2cQ5ejq6AmmA7ELh0OFQyHCblDhEKiwJ1R1IETY0dYWAJ++1eJgAAAA"
    Pos8  = "H4sIAAAAAAAACnOMdEx3BAInR2cQ5ejq6AmmA1GF3cohwuFQ4VCoMFR1CFTYE2pIIETY0dYWAD7sVuZgAAAA"
    Pos9  = "H4sIAAAAAAAACnOMckx3BAInR2cQ5ejq6AmmA6HC6RBht3KIcDhUOBQqDFUdAhX2hBoSCBF2tLUFAE3hAj9gAAAA"
    Pos10 = "H4sIAAAAAAAACnNMdEx3BAInR2cQ5ejq6Ammo6DC6RBht3KIcDhUOBQqDFUdAhX2hBoSCBF2tLUFAA+X+eNgAAAA"
    Pos11 = "H4sIAAAAAAAACnNMckx3BAInR2cQ5eie7gmmo6DC6RBht3KIcDhUOBQq7AgRDoEKe0KEXQMhwo62tgBaURTbYAAAAA=="
    Pos12 = "H4sIAAAAAAAACnNMdkx3BAKnYmcQ5eie7gmmo6DC6RBht3KIcDhUOBQq7AgRDoEKe0KEXQMhwo62tgBMCQqHYAAAAA=="
    PositionArray = [  Pos, Pos0 ,Pos1 ,Pos2 ,Pos3 
                     ,Pos4 ,Pos5 ,Pos6 ,Pos7 
                     ,Pos8 ,Pos9 ,Pos10 ,Pos11 
                     ,Pos12]
    num = 0
    for Position in PositionArray:
        continue
        retVal = teamCodeDecoder(Position)
        print(retVal + " " + str(num))
        num+=1
        teamCodeDecoder(Position)
        print(teamCodeDecoder(Position))
    print()
    Empty = "H4sIAAAAAAAACnMMdEx3BAInR2cQ5ejq6AmmqSLsaGsLANDKykhgAAAA"
    Stuffed = "H4sIAAAAAAAAChXMMQ6AIAxG4SsxsDL8pSolIdgweYLWeAA9vrB+eXlsDIuGjlyIDBGiWsGW3fHgRD7IX4TJQxbfatesR9lJEUhaX8z4ZE3Gxm6rbr0CSOkHH5vN82AAAAA="
    Custom = "H4sIAAAAAAAAChXMMQqFQAwA0StZ2FpMYnTzRWQRQWuLCBaWu8f/2g2vGBl7ShsImuwKnuLZEn0lSr4/HlShCT8nR2+NyoFvmgbJmPi8OLJzVf8mqxlg+LH83ui6P0LVX0dgAAAA"

    Iden   = "H4sIAAAAAAAACi3MIQ6AMBBE0VvhKma3UDZQSAUJtSAGQzAkvT4rGPkzebqDxIaeGkWIp1hNI/QGG08sWZNcDavnyYAOhC837aMUvLCyJsjhiDPz9iO0aoP/QvgAUiXNXWAAAAA="
    # Iden0  = "H4sIAAAAAAAACnMMdEx3BAInR2cQ5ejq6AmmqSLsaGsLANDKykhgAAAA"
    # Iden1  = "H4sIAAAAAAAACnMMdEx3BAInR2cQ5ejq6AmmKRL2hAo72toCABdY0EJgAAAA"
    # Iden2  = "H4sIAAAAAAAACnMMdEx3BAInR2cQ5ejq6AmmKRL2hQo72toCAJUrCfJgAAAA"
    # Iden3  = "H4sIAAAAAAAACnMMdEx3BAInR2cQ5ejq6AmmKRIOhAo72toCAJl95VZgAAAA"
    # Iden4  = "H4sIAAAAAAAACnMMdEx3BAInR2cQ5ejq6AmmKRIOhQo72toCABsOPOZgAAAA"
    # Iden5  = "H4sIAAAAAAAACnMMdEx3BAInR2cQ5ejq6AmmKRKOhAo72toCANycJuxgAAAA"
    # Iden6  = "H4sIAAAAAAAACnMMdEx3BAInR2cQ5ejq6AmmKRJOhgo72toCAESP4yZgAAAA"
    # Iden7  = "H4sIAAAAAAAACnMMdEx3BAInR2cQ5ejq6AmmKRJOhwo72toCAMb8OpZgAAAA"
    # Iden8  = "H4sIAAAAAAAACnMMdEx3BAInR2cQ5ejq6AmmKRLOhgo72toCAAFuIJxgAAAA"
    # Iden9  = "H4sIAAAAAAAACnMMdEx3BAInR2cQ5ejq6AmmKRLOhwo72toCAIMd+SxgAAAA"
    # Iden10 = "H4sIAAAAAAAACnMMdEx3BAInR2cQ5ejq6AmmKRIuhgo72toCAI9LFYhgAAAA"
    # Iden11 = "H4sIAAAAAAAACnMMdEx3BAInR2cQ5ejq6AmmKRIuhwo72toCAA04zDhgAAAA"
    # Iden12 = "H4sIAAAAAAAACnMMdEx3BAInR2cQ5ejq6AmmKRI2gAo72toCAGE0v8dgAAAA"

    Iden0   = "H4sIAAAAAAAACnMMdEx3BAInR2cQ5ejq6AmmqSLsaGsLANDKykhgAAAA"
    Iden1   = "H4sIAAAAAAAACnNMd0x3BAInR2cQ5ejq6AmmA6kh7GhrCwC3wTlsYAAAAA=="
    Iden2   = "H4sIAAAAAAAACnMsd0x3BAInR2cQ5ejq6AmmA6kh7GhrCwAyxKy8YAAAAA=="
    Iden3   = "H4sIAAAAAAAACnNydEx3BAInR2cQ5ejq6AmmA6kh7GhrCwBSXyUiYAAAAA=="
    Iden4   = "H4sIAAAAAAAACnMKdEx3BAInR2cQ5ejq6AmmqSLsaGsLANdasPJgAAAA"
    Iden5   = "H4sIAAAAAAAACnNKd0x3BAInR2cQ5ejq6AmmA6kh7GhrCwCwUUPWYAAAAA=="
    Iden6   = "H4sIAAAAAAAACnMqd0x3BAInR2cQ5ejq6AmmA6kh7GhrCwA1VNYGYAAAAA=="
    Iden7   = "H4sIAAAAAAAACnN2dEx3BAInR2cQ5ejq6AmmA6kh7GhrCwCQ0iP9YAAAAA=="
    Iden8   = "H4sIAAAAAAAACnMOdEx3BAInR2cQ5ejq6AmmqSLsaGsLABXXti1gAAAA"
    Iden9   = "H4sIAAAAAAAACnNOd0x3BAInR2cQ5ejq6AmmA6kh7GhrCwBy3EUJYAAAAA=="
    Iden10  = "H4sIAAAAAAAACnMud0x3BAInR2cQ5ejq6AmmA6kh7GhrCwD32dDZYAAAAA=="
    Iden11  = "H4sIAAAAAAAACnNxdEx3BAInR2cQ5ejq6AmmA6kh7GhrCwAdeaGNYAAAAA=="
    Iden12  = "H4sIAAAAAAAACnMJdEx3BAInR2cQ5ejq6AmmqSLsaGsLAJh8NF1gAAAA"
    Iden13  = "H4sIAAAAAAAACnNJd0x3BAInR2cQ5ejq6AmmA6kh7GhrCwD/d8d5YAAAAA=="
    # IdentityArray = [  Iden0 ,Iden1 ,Iden2 ,Iden3 
    #                  ,Iden4 ,Iden5 
    #                   ,Iden6 ,Iden7 
    #                  ,Iden8 ,Iden9 ,Iden10 ,Iden11 
    #                   ,Iden12
    # ]
    IdentityArray = [  Empty, Custom, Stuffed ]
    num = 0
    for Identity in IdentityArray:
        # continue
        retVal = teamCodeDecoder(Identity)
        print(retVal + " " + str(num))
        num+=1
        # print(teamCodeDecoder(Identity))
    Test = "H4sIAAAAAAAACnMMdEx3BAInR2cQ5ejq6AmmqSLsaGsLANDKykhgAAAA"
    # print(teamCodeDecoder(Test))
