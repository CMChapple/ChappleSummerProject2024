#Python 3.12.3

import functions as asFunc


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

# Gets variables from user A
sessID = str(input("Enter a session ID: "))
p = int(input("Enter a Private Key: "))
r = int(input("Enter a Nonce Value: "))
t = int(input("Enter a Hidden Value: "))
m = str(input("Enter a Payload: "))


# Calculates elliptic curve points
R = r * asFunc.G
P = p * asFunc.G
T = t * asFunc.G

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
lines = asFunc.gate(sessID, '2')

# Inputs variables from UserB's public file
bS = lines[1][3:-1]
bR = lines[2][3:-1]
bP = lines[4][3:-1]
mB = lines[5][3:-1]

bs = bS + t

if asFunc.confirm(bs, (bR + T), [bR, T, bP, mB], bP):
    print("Verification Succeeded\nUser B's Signature is", bs)
    asFunc.writeTo([sessID + '3', str(bs)])