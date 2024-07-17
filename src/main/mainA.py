import functions as fun
from secrets import randbelow as random


# Generates variables for the cryptographic formulas
p = random(99999999999999999999999999999999999999999999)
r = random(99999999999999999999999999999999999999999999)
t = random(99999999999999999999999999999999999999999999)
# Gets payload from user A
m = str(input("Enter the Payload: "))

# Calculates public variables from private variables and a elliptic curve point
P = p * fun.G
R = r * fun.G
T = t * fun.G

# Calculates the signature
# Formula: s = r + t + H(R+T || P || m) * p
s = fun.calcS((r + t), [R,T,P,m], p)
# Formula: s' = s - t
S = s - t

# Writes adaptor signature to user A's AS document
fun.writeTo("src/dataTransfers/userAAS.txt", [str(S), str(R), str(T)])
# Writes public key and payload to the public information document
fun.writeTo("src/dataTransfers/publicInformation.txt", [str(P),str(m)])

# Buffers the code so that user B can execute their first set of code
input("Press ENTER only once user B's Adaptor has been updated")
inFile = open("src/dataTransfers/publicInformation.txt", "r")
inFile.readline()
inFile.readline()
bP = int(inFile.readline()[:-1])
bm = inFile.readline()[:-1]
inFile.close()

inFile = open("src/dataTransfers/userBAS.txt", "r")
bS = int(inFile.readline()[:-1])
bR = int(inFile.readline()[:-1])
inFile.close()

# Confirms user A's inputs
# Formula: s' * G ?= R + H(R + T || P || m) * P
print("verifying ... ")
if (fun.confirm(bS + t, bR + T, [bR,T,bP,bm], bP)):
    print("verification successful\n")
    bs = bS + t
    print(bs)
    fun.appendTo(4, "src/dataTransfers/publicInformation", bs)

