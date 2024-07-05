import adaptSigFunctions as asFunc

inputFile = open("AdaptSig/userBtoA.txt", "r")

sB = inputFile.readline()[4:-1]
aR = inputFile.readline()[3:-1]
T = inputFile.readline()[3:-1]
mA = inputFile.readline()[3:-1]
P = inputFile.readline()[3:-1]

inputFile.close()