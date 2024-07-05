import adaptSigFunctions as asFunc

# Obtains commitment from user 'A'
key = int(input("Enter a Private Key: "))
nonce = int(input("Enter a Nonce Value: "))
hiddenValue = int(input("Enter a Hidden Value: "))
payload = str(input("Enter a Payload: "))


# Converts aliases into formula terms
p = key
r = nonce
t = hiddenValue
m = payload

# Calculates elliptic curve points
R = int (asFunc.double_and_add(r).x())
P = int (asFunc.double_and_add(p).x())
T = int (asFunc.double_and_add(t).x())

# Calculates signature and public signature
hashInt = asFunc.hashAndInt(R, T, P, m)
s = r + t + (hashInt * p)
# Public Signature
sB = s - t

# Writes variables to public file
asFunc.writeTo("AdaptSig/userAtoB.txt", ["s': " + str(sB), 
                                         "R: " + str(R),
                                         "T: " + str(T),
                                         "m: " + str(m),
                                         "P: " + str(P)])


# Buffer in between user B and user A pt 2
input("\n\nPress ENTER once user B has confirmed")

# Inputs variables from UserB's public file
inputFile = open("AdaptSig/userAtoB.txt", "r")
bS = float(inputFile.readline()[3:-1])
bR = float(inputFile.readline()[3:-1])
inputFile.readline()
mB = inputFile.readline()[3:-1]
inputFile.close()

value1 = float(s+t * asFunc.G.x())
value2 = float(bR) + float(T) + asFunc.hashAndInt(bR,T,P,mB) * P

if abs(value1/value2) > 0.99999999 or abs(value1/value2) < 1.0000001:
    print("Verification Succeeded\nTransaction Complete")
    sC = sB + t

    asFunc.writeTo("AdaptSig/userAtoB.txt", [str(sC)])
