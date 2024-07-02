import adaptSigFunctions as asFunc
from ecdsa import NIST256p as Curve
from ecdsa import ellipticcurve, curves


# Initializes curve vars for calculations

curve = Curve
G = curve.generator
order = G.order()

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

R = asFunc.double_and_add(r, G)
P = asFunc.double_and_add(p, G)
T = asFunc.double_and_add(t, G)

# Calculates commit
hashInt = asFunc.hashAndInt(R.x(), T.x(), P.x(), m)
commit = r + t + hashInt * p

s = commit

sB = s - t

outputFile = open("userAtoB.txt", "w")
outputFile.write(str(sB))
outputFile.write("\n" + str(R.x()))
outputFile.write("\n" + str(T.x()))
outputFile.close()
