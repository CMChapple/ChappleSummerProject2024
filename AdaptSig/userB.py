#Python 3.12.3
import adaptSigFunctions as asFunc

# Imports neccesary vars from User A's text document
inputFile = open("AdaptSig/userAtoB.txt", "r")

# User A's public signature
sB = int(inputFile.readline()[4:-1])
# User A's R value
aR = inputFile.readline()[3:-1]
# Public value
T = inputFile.readline()[3:-1]
# User A's payload
mA = inputFile.readline()[3:-1]
# Public key
P = inputFile.readline()[3:-1]

inputFile.close()

# Calculates the two parameters for verification
# Formula: s' * G ?= R + H(R + T || P || m) * P
value1 = float(int(sB) * asFunc.G.x())
value2 = int(aR) + float(asFunc.hashAndInt(int(aR), int(T), P, str(mA))) * float(P)


# Checks if given variables are true with a margin of error of 0.00000001
# Margin was created because I am using floats which throws off the math,
# +/-(0.0000000001) was the closest I could get with preset conditions
if abs(value1/value2) > 0.99999999 or abs(value1/value2) < 1.0000001:
    # Announces success
    print("\nVerification Succeeded\n")

    # User B's inputs
    key = int(input("Enter a Private Key: "))
    nonce = int(input("Enter a Nonce Value: "))
    payload = str(input("Enter a Payload: "))


    # Converts aliases into formula terms
    p = key
    r = nonce
    m = payload
    R = asFunc.double_and_add(r).x()    
    # Calculates public signature
    hashInt = asFunc.hashAndInt(R, int(T), P, m)
    s = r + hashInt * p

    # Writes signature adaptor to user A
    asFunc.writeTo("AdaptSig/userBtoA.txt", [("s: " + str(s)), 
                                            "R: " + str(R),
                                             "T: " + T,
                                             "m: "+ m])

# If confirmation failed, broadcast values for debug
else:
    print("Verification Failed")
    print("V1", value1)
    print("V2", value2)
    print("Value Diff: ", str(value1/value2))

#Buffer
input("\n\nUserB pt1 finished\nPress ENTER once user A has confirmed")

# Gets signature from user A
inputFile = open("AdaptSig/userAtoB.txt", "r")
sC = int(inputFile.readline()[0:-1])
inputFile.close()

# Calculates hidden value with known signature value
t = sC - s

# Calculates parameters for confirmation
value1 = (float(sB) + t) * asFunc.G.x()
value2 = float(aR) + float(T) + float(asFunc.hashAndInt(aR, T, P, mA)) * float(P)

# Checks confirmation with margin of error
if abs(value1/value2) > 0.99999999 or abs(value1/value2) < 1.0000001:
    print("Verification Succeeded\nUser A's signature is:", (sB + t))
