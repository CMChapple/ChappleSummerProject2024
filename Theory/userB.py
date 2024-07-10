#Python 3.12.3

import functions as asFunc

sessID = str(input("Enter the session ID: "))

# Imports neccesary vars from User A's text document
inputFile = open("Theory/dataTransfer.txt","r")
lines = inputFile.readlines()


asFunc.gate(sessID, '1')

inputFile.close()

# User A's public signature
sB = int(lines[1][4:-1])
# User A's R value
aR = int(lines[2][3:-1])
# Public value
T = int(lines[3][3:-1])
# User A's payload
mA = str(lines[4][3:-1])
# Public key
P = float(lines[5][3:-1])


# Calculates the two parameters for verification
# Formula: s' * G ?= R + H(R + T || P || m) * P
value1 = float(sB * asFunc.G.x())
value2 = aR + float(asFunc.hashAndInt(aR, T, P, mA)) * P


# Checks if given variables are true with a margin of error of 0.00000001
# Margin was created because I am using floats which throws off the math,
# +/-(0.0000000001) was the closest I could get with preset conditions
if abs(value1-value2) < asFunc.marginOfError:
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
    R = asFunc.double_and_add(r)
    P = asFunc.double_and_add(p)    
    # Calculates public signature
    hashInt = asFunc.hashAndInt(R, int(T), P, m)
    s = r + hashInt * p

    # Writes signature adaptor to user A
    asFunc.writeTo([sessID + '2',
                     "s: " + str(s), 
                     "R: " + str(R),
                     "T: " + str(T),
                     "m: "+ m])

# If confirmation failed, broadcast values for debug
else:
    print("Verification Failed")
    print("V1", value1)
    print("V2", value2)
    print("Value Diff: ", str(value1/value2))

#Buffer
inputFile = open("Theory/dataTransfer.txt","r")
lines = inputFile.readlines()
while lines[0] != sessID + '3':
    input("\n\nUserB pt1 finished\nPress ENTER once user A has confirmed")

# Gets signature from user A
inputFile = open("Theory/datatTransfer.txt", "r")
sC = int(inputFile.readline()[0:-1])
inputFile.close()

# Calculates hidden value with known signature value
t = sC - s

# Calculates parameters for confirmation
value1 = (float(sB) + t) * asFunc.G.x()
value2 = float(aR) + float(T) + float(asFunc.hashAndInt(aR, T, P, mA)) * float(P)

# Checks confirmation with margin of error
if abs(value1-value2) > asFunc.marginOfError:
    print("Verification Succeeded\nUser A's signature is:", (sB + t))
