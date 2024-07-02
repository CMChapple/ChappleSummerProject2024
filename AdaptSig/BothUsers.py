# Used for hashes
import hashlib as Hash
# Used for elliptic curves
from ecdsa import NIST256p as Curve
from ecdsa import ellipticcurve, curves
# Used for hash to integer conversion
import binascii as Binary

# Note: This code assumes that there are only two users
# user 'A' or user 'B' and as a demonstration, both 'users'
# can be piloted from the same machine

# Obtains commitment from user 'A'
# For naming convention, all inputs from user 'A'
# begins with 'a' to distinguish from user 'B'
aKey = int(input("Enter a Private Key: "))
aNonce = int(input("Enter a Nonce Value: "))
aHiddenValue = int(input("Enter a Hidden Value: "))
aPayload = str(input("Enter a Payload: "))


# Converts aliases into formula terms
p = aKey
r = aNonce
t = aHiddenValue
m = aPayload


# Full disclosure, this code is from Chat-GPT
# I understand it as far as code goes, but
# elliptic curves are beyond my understanding
# All comments are my own

# Initializes curve vars for calculations
curve = Curve
G = curve.generator
order = G.order()

# Creates points from a scalar value and the 'G' value
def double_and_add(scalar, point):
    result = ellipticcurve.INFINITY
    addend = point

    while scalar:
        if scalar & 1:
            result = result + addend
        addend = addend + addend
        scalar >>= 1

    return result

# Calls function to generate points (See directly above)
R = double_and_add(r, G)
P = double_and_add(p, G)
T = double_and_add(t, G)

# Generates a hash and returns it as an integer
def hashAndInt(rx, tx, px, m):
    # Calculates values inputed into the hash
    preHash = rx + tx
    preHash = str(preHash) + str(px) + m
    # Generates hash as sha256
    preHash = bytes(preHash, 'utf-8')
    hashValue = Hash.new('sha256')
    hashValue.update(preHash)
    
    # Transitions hash into int form
    hashBin = hashValue.digest()
    hashInt = int.from_bytes(hashBin, byteorder='big')

    # Returns integer value of hash
    return hashInt


aHashInt = hashAndInt(R.x(), T.x(), P.x(), m)

aCommit = r + t + aHashInt * p

# Outputs aCommit
print("\nCommitment of User 'A' is: ", aCommit)

s = aCommit

sB = s - t

print("\n\nFor User B")
print("\n  Signature Adaptor: ", sB)
print("\n  Nonce: ", R.x())
print("\n  Hidden Value: ", T.x())

bKey = int(input("\n\nEnter a Private Key: "))
bNonce = int(input("Enter a Nonce Value: "))
bPayload = str(input("Enter a Payload: "))

p = bKey
r = bNonce
m = bPayload

R = double_and_add(r, G)
P = double_and_add(p, G)

bHashInt = hashAndInt(R.x(), T.x(), P.x(), m)

bCommit = r + bHashInt * p

s = bCommit


print("\n\nFor User A")
print("\n  Signature Adaptor: ", s)
print("\n  Nonce: ", R.x())
print("\n  Hidden Value: ", T.x())

