import adaptSigFunctions as asFunc
import universalVars as uv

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
R = asFunc.double_and_add(r).x()
uv.P = asFunc.double_and_add(p).x()
T = asFunc.double_and_add(t).x()

# Calculates commit
hashInt = asFunc.hashAndInt(R, T, uv.P, m)
s = r + t + hashInt * p
sB = s - t


asFunc.writeTo("AdaptSig/userAtoB.txt", ["s': " + str(sB), 
                                         "R: " + str(R),
                                         "T: " + str(T)])


asFunc.writeTo("AdaptSig/userA.txt", ["p: " + str(p), 
                                      "r: " + str(r),
                                      "t: " + str(t), 
                                      "m: " + str(m),
                                      "R: " + str(R),
                                      "T: " + str(T), 
                                      "s: " + str(s),
                                      "s': " + str(sB)])

uv.mA = m

# Buffer inbetween user A and user B's parts
print("\n\nOnly proceed once recipent has confirmed")
print("that their end of the transaction has been")
print("completed")
input("Press ENTER to proceed")

