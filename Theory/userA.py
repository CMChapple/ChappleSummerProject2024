import adaptSigFunctions as asFunc

# Variables, deffinitions, and permissions
# p - private key - used to encrypt the data. User B should not know this value
# r - nonce - Number-Used-Once - Any value that can not be repeated in the transaction. User B should not know this value
# t - hidden value - Value used to obscure signature. User B should be able to deduce this value, only after user A completes the transaction
# m - payload - contains the data that will be transfered to user B. User B should have prior knowledge in order to verify the public signature
# G - elliptic curve point - A very large prime number used to make variables public
# P - public key - (pG) - A shared key used to verify the validity of a signature. User B should have prior knowledge of this
# R - public nonce - (rG) - A shared nonce value. User B should be given this in the adaptor signature
# T - public value - (tG) - A value used by both users. User B should be given this in the adaptor signature
# s - signature - The value needed to complete the blockchain transaction. User B should deduce this value after User A finishes the transaction
# S - adapted signature - The distorted signature that can be shared. User B should be given this in the adaptor signature

# Obtains commitment from user 'A'
sessID = str(input("Enter a session ID: "))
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
R = int (asFunc.double_and_add(r))
P = int (asFunc.double_and_add(p))
T = int (asFunc.double_and_add(t))

# Calculates signature and public signature
hashInt = asFunc.hashAndInt(R, T, P, m)
s = r + t + (hashInt * p)
# Public Signature
S = s - t

# Writes variables to public file
asFunc.writeTo( [sessID + '1',
                 "s': " + str(S), 
                 "R: " + str(R),
                 "T: " + str(T),
                 "m: " + str(m),
                 "P: " + str(P)]
                 )


# Buffer in between user B and user A pt 2
inputFile = open("dataTransfer.txt", "r")
while(inputFile.readline() != sessID + '2'):
    input("\n\nPress ENTER once user B has confirmed")

# Inputs variables from UserB's public file
bS = float(inputFile.readline()[3:-1])
bR = float(inputFile.readline()[3:-1])
inputFile.readline()
mB = inputFile.readline()[3:-1]
inputFile.close()

value1 = float(s+t * asFunc.G)
value2 = float(bR) + float(T) + asFunc.hashAndInt(bR,T,P,mB) * P

if abs(value1/value2) > 1 - asFunc.marginOfError or abs(value1/value2) < 1 + asFunc.marginOfError:
    print("Verification Succeeded\nTransaction Complete")
    sC = bS + t

    asFunc.writeTo([str(sC)], 3)
