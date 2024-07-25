#Python 3.12.3

# Used for hashes
import hashlib as Hash
# Used for elliptic curves
from ecdsa import NIST256p as elCur
G = (elCur.generator).x()

from decimal import Decimal, getcontext
getcontext().prec = 200

fileName = "AdaptorSignature/Theory/dataTransfer.txt"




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

    # Returns integer value of hash as an integer
    return hashInt

# Writes variables onto dataTransfer.txt
def writeTo(entries):
    writeFile = open(fileName, "w")
    for item in entries:
        writeFile.write(item + "\n")
    writeFile.close()
    print("\nFile Written @", fileName)

# Waits until file is updated and user inputs to continue
def gate(index, turn):
    # Waits for user to continue
    input("\nPress ENTER once the other party confirms")

    # Stores contents of file onto fileLines
    file = open(fileName, "r")
    fileLines = file.readlines()
    file.close()

    # Repeats code above until the file's signature matches
    while fileLines[0][:-1] != index + turn:
        input("\nPress ENTER once the other party confirms")
        file = open(fileName, "r")
        fileLines = file.readlines()
        file.close()

    # Returns content of file
    return fileLines

def confirm(sig, add, hash, mult):
    sig = Decimal(sig) * Decimal(G)
    hash = Decimal(hashAndInt(hash[0], hash[1], hash[2], hash[3]))
    value = Decimal(add) + (hash * Decimal(mult))
    if sig == value:
        return True
    else:
        print("Verification Failed")
        print("V1:", sig)
        print("V2:", value)
        print("V1/V2:", str(sig/value))
        print("V1-V2:", str(sig-value))
        return False