import functions as fun
from secrets import randbelow as random

inFile = open("src/dataTransfers/publicInformation.txt", "r")
aP = int(inFile.readline()[:-1])
am = inFile.readline()[:-1]
inFile.close()

inFile = open("src/dataTransfers/userAAS.txt", "r")
aS = int(inFile.readline()[:-1])
aR = int(inFile.readline()[:-1])
aT = int(inFile.readline()[:-1])
inFile.close()

# Confirms user A's inputs
# Formula: s' * G ?= R + H(R + T || P || m) * P
print("verifying ... ")
if (fun.confirm(aS, aR, [aR,aT,aP,am], aP)):
    print("verification successful\n")

    # Generates variables for the cryptographic formulas
    p = random(99999999999999999999999999999999999999999999)
    r = random(99999999999999999999999999999999999999999999)
    # Gets payload from user B
    m = str(input("Enter the Payload: "))

    # Calculates public variables from private variables and a elliptic curve point
    P = p * fun.G
    R = r * fun.G

    # Calculates the signature
    # Formula: s = r + H(R+T || P || m) * p
    S = fun.calcS(r, [R,aT,P,m], p)

    # Writes adaptor signature to user B's AS document
    fun.writeTo("src/dataTransfers/userBAS.txt", [str(S), str(R), str(aT)])
    # Writes public key and payload to the public information document
    fun.appendTo(2,"src/dataTransfers/publicInformation.txt", [str(P),str(m)])

    input("First Half Complete\nWait for confirmation from user A")
    
    inFile = open("src/dataTransfers/publicInformation.txt", "r")
    inFile.readline()
    inFile.readline()
    inFile.readline()
    inFile.readline()
    s = inFile.readline()[:-1]
    inFile.close()

    print("verifying ... ")
    if fun.confirm(s,R + aT, [R,aT,P,m], p):
        print("verification successful\n")
        print(aS + (s-S))

else:
    print("Ensure that user A has confirmed\nthat they have completed their end\nof the code")