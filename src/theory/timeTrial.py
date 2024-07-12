
#Python 3.12.3
import time
for i in range(0,10000):
    fileTime = open("My Time Trials/myTimeTrials.txt", "a")
    times = []

    for i in range(0,1):
        t0 = time.time()

        import functions as asFunc1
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
        sessID = "36"
        Ap = 63212487543289612345671589032174021657821340391824732153672148701237508342
        Ar = 12474892317589346902345643278162471263546372657843267861276345678231546789
        At = 23453426786127894621378534281098937418375674328172389401256473829567238435
        Am = "AFHSJKfohk;dsoiawr432rjHFipr89AIUhiuF(&hg^&gsfsd8*(#hfdgsuyia))"


        # Calculates elliptic curve points
        AR = Ar * asFunc.G
        AP = Ap * asFunc.G
        AT = At * asFunc.G

        # Calculates signature and public signature
        hashInt = asFunc.hashAndInt(AR, AT, AP, Am)
        As = Ar + At + (hashInt * Ap)
        # Public Signature
        AS = As - At

        # Writes variables to public file
        asFunc.writeTo( [sessID + '1',
                        "s': " + str(AS), 
                        "R: " + str(AR),
                        "T: " + str(AT),
                        "m: " + str(Am),
                        "P: " + str(AP)]
                        )

        file = open(asFunc.fileName, "r")
        lines = file.readlines()
        file.close()

        # User A's public signature
        aS = int(lines[1][4:-1])
        # User A's R value
        aR = int(lines[2][3:-1])
        # Public value
        aT = int(lines[3][3:-1])
        # User A's payload
        mA = str(lines[4][3:-1])
        # Public key
        aP = int(lines[5][3:-1])



        # Calculates the two parameters for verification
        # Formula: s' * G ?= R + H(R + T || P || m) * P
        if asFunc.confirm(aS, aR, [aR,aT,aP,mA], aP):
            # Announces success
            print("\nVerification Succeeded\n")

            # User B's inputs & calculations
            Bp = 54325678326412748954372657981249807234
            Br = 63469239478260515876545673254368997657
            Bm = "jGUKJhfjpdiuTgHJTUYrhgJfyuR(&tiuFgSrtifhLJFg)"
            BR = Br * asFunc.G
            BP = Bp * asFunc.G

            # Calculates public signature
            hashInt = asFunc.hashAndInt(BR, int(aT), BP, Bm)
            BS = Br + hashInt * Bp

            # Writes signature adaptor to user A
            asFunc.writeTo([sessID + '2',
                            "s: " + str(BS), 
                            "R: " + str(BR),
                            "T: " + str(aT),
                            "P: " + str(BP),
                            "m: "+ Bm])
            

        file = open(asFunc.fileName, "r")
        lines = file.readlines()
        file.close()

        # Inputs variables from UserB's public file
        bS = int(lines[1][3:-1])
        bR = int(lines[2][3:-1])
        bP = int(lines[4][3:-1])
        bm = str(lines[5][3:-1])

        bs = bS + At
        if asFunc.confirm(bs, (bR + AT), [bR, AT, bP, bm], bP):
            print("Verification Succeeded\nUser B's Signature is", bs)
            asFunc.writeTo([sessID + '3', str(bs)])

        file = open(asFunc.fileName, "r")
        lines = file.readlines()
        file.close()

        # Gets signature from user A
        Bs = int(lines[1][:-1])

        # Calculates hidden value with known signature value
        at = Bs - BS

        # Calculates parameters for confirmation
        if asFunc.confirm(aS + at, aR + aT, [aR, aT, aP, mA], aP):
            print("Verification Succeeded\nUser A's signature is:", (aS + at))

        t1 = time.time()
        times += [t1-t0]

    a = 0
    for i in times:
        a += i
    a /= len(times)
    fileTime.write(" " + str(a))
    fileTime.close()