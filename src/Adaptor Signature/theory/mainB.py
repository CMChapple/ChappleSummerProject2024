#Python 3.12.3

import functions as asFunc

sessID = str(input("Enter the session ID: "))

# Imports neccesary vars from User A's text document
lines = asFunc.gate(sessID, '1')

# User A's public signature
aS = int(lines[1][4:-1])
# User A's R value
aR = int(lines[2][3:-1])
# Public value
T = int(lines[3][3:-1])
# User A's payload
mA = str(lines[4][3:-1])
# Public key
aP = int(lines[5][3:-1])


# Calculates the two parameters for verification
# Formula: s' * G ?= R + H(R + T || P || m) * P
if asFunc.confirm(aS, aR, [aR,T,aP,mA], aP):
    # Announces success
    print("\nVerification Succeeded\n")

    # User B's inputs & calculations
    p = int(input("Enter a Private Key: "))
    r = int(input("Enter a Nonce Value: "))
    m = str(input("Enter a Payload: "))
    R = r * asFunc.G
    P = p * asFunc.G

    # Calculates public signature
    hashInt = asFunc.hashAndInt(R, int(T), P, m)
    S = r + hashInt * p

    # Writes signature adaptor to user A
    asFunc.writeTo([sessID + '2',
                     "s: " + str(S), 
                     "R: " + str(R),
                     "T: " + str(T),
                     "P: " + str(P),
                     "m: "+ m])
    
    # Waits for user A
    lines = asFunc.gate(sessID, '3')

    # Gets signature from user A
    s = int(lines[1][0:-1])

    # Calculates hidden value with known signature value
    t = s - S

    # Calculates parameters for confirmation
    if asFunc.confirm(aS + t, aR + T, [aR, T, aP, mA], aP):
        print("Verification Succeeded\nUser A's signature is:", (aS + t))