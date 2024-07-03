import adaptSigFunctions as asFunc
import universalVars as uv

# 
key = int(input("Enter a Private Key: "))
nonce = int(input("Enter a Nonce Value: "))
payload = str(input("Enter a Payload: "))


# Converts aliases into formula terms
p = key
r = nonce
m = payload


#Calculates and imports points
inputFile = open("AdaptSig/userAtoB.txt", "r")

sB = inputFile.readline()[4:]
aR = inputFile.readline()[3:]
R = asFunc.double_and_add(r).x()
T = inputFile.readline()[3:]
P = inputFile.readline()[3:]

inputFile.close()



# Calculates commit
hashInt = asFunc.hashAndInt(R, int(T), P, m)
commit = r + hashInt * p

s = commit

asFunc.writeTo("AdaptSig/userBtoA.txt", [("s': " + sB), 
                                         "R: " + str(R),
                                         "T: " + T])

print("File Written @ 'userBtoA.txt'")


asFunc.writeTo("AdaptSig/userB.txt", ["p: " + str(p), 
                                      "r: " + str(r),
                                      "m: " + str(m),
                                      "R: " + str(R.x()), 
                                      ("P: " + P),
                                      ("T: " + T), 
                                      "s: " + str(s),
                                      ("s': " + sB),
                                      "aR: " + aR])