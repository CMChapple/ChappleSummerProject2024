# Used for hashes
import hashlib as Hash
# Used for elliptic curves
from ecdsa import NIST256p as Curve
from ecdsa import ellipticcurve, curves
# Used for hash to integer conversion
import binascii as Binary



curve = Curve
G = curve.generator
order = G.order()

marginOfError = 0.0000001

# Full disclosure, this function is from Chat-GPT
# I understand it as far as code goes, but
# elliptic curves are beyond my understanding
# All comments are my own
def double_and_add(scalar):
    result = ellipticcurve.INFINITY
    addend = G

    while scalar:
        if scalar & 1:
            result = result + addend
        addend = addend + addend
        scalar >>= 1

    return result.x()

# Generates a hash and returns it as an integer
def hashAndInt(R, T, P, m):
    # Calculates values inputed into the hash
    preHash = R + T
    preHash = str(preHash) + str(P) + str(m)
    # Generates hash as sha256
    preHash = bytes(preHash, 'utf-8')
    hashValue = Hash.new('sha256')
    hashValue.update(preHash)
    
    # Transitions hash into int form
    hashBin = hashValue.digest()
    hashInt = int.from_bytes(hashBin, byteorder='big')

    # Returns integer value of hash
    return hashInt


def writeTo(entries, turnID):
    writeFile = open("dataTransfer.txt", "w")
    for item in entries:
        writeFile.write(item + "\n")
    writeFile.close()
    print("\nFile Written @ dataTransfer.txt")

def calcS(R,T,P,m,r,t,p):
    hashInt = hashAndInt(R, T, P, m)
    return r + t + (hashInt * p)