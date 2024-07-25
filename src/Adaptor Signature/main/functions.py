import hashlib as Hash
from ecdsa import NIST256p
from decimal import Decimal, getcontext

getcontext().prec = 200
G = (NIST256p.generator).x()

# Creates a hash of given values, and returns it in int form
# Takes three ints and a str value respectivley
def hashAndInt(R, T, P, m):
    # Calculates values inputed into the hash
    preHash = R + T
    #print("ph1:", preHash)
    preHash = str(preHash) + str(P) + str(m)
    #print("ph2:", preHash)
    # Stores content as bytes as preq for hashing
    preHash = bytes(preHash, 'utf-8')
    # Creates hash object
    hashValue = Hash.new('sha256')
    # Transfers byte value into a hash
    hashValue.update(preHash)
    
    # Transitions hash into int form
    hashBin = hashValue.digest()
    hashInt = int.from_bytes(hashBin, byteorder='big')

    #print(hashInt)
    # Returns integer value of hash
    return hashInt

# Writes variables onto documents
# Takes a file name and a list of values
def writeTo(fileName, entries):
    writeFile = open(fileName, "w")
    for item in entries:
        writeFile.write(item + "\n")
    writeFile.close()
    # Confirms success and destination address
    print("\nFile Written @", fileName)

def appendTo(linesSkipped, fileName, entries):
    readFile = open(fileName, "r")
    y = readFile.readlines()
    writeFile = open(fileName, "w")
    
    
    for i in range (0,linesSkipped):
        writeFile.write(y[i])
    for item in entries:
        writeFile.write(item + "\n")
    writeFile.close()
    readFile.close()

def calcS(add,hash,mult):
    hash = Decimal(hashAndInt(hash[0], hash[1], hash[2], hash[3]))
    s = Decimal(add) + Decimal(hash) * Decimal(mult)
    return s

# Completes calculations for varifications
# Takes the following: int, int, [int,int,int,str], int
# Formula: sig * G ?= add + H(hash[0] + hash[1] || hash [3] || hash[4]) * mult
# Where (?=) = If equals ; (H()) = Hash of, as an int ; (||) = Concatinate
def confirm(sig, add, hash, mult):
    sig = Decimal(sig) * Decimal(G)
    value = calcS(add,hash,mult)
    if sig == value:
        return True
    else:
        print("Verification Failed\n", sig, "\n", value, "\n", add)
        return False
    
