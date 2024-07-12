==================================================================================================================
                                                About ./Theory
==================================================================================================================
|                                                                                                                |
|   This folder is meant to act as a user friendly demonstration of what this program does. It includes          |
|   safegaurds and gaurentees that the program is run correctly with less trust. These safegaurds include checks |
|   to make sure that the inputs are correct, specific prompts, and one shared .txt document for sharing         |
|   variables. These make the program less efficient which is why it is a seperate program rather than standard, |
|   but make a better user experience.                                                                           |
|                                                                                                                |
==================================================================================================================
                                                How to opperate
==================================================================================================================
|                                                                                                                |
|   1. Session ID                                                                                                |
|       Both users must agree on a session ID, this should be unique to the user. Session ID is used to verify   |
|       that the data stored in dataTransfer.txt is from the current session. The actual value does not matter,  |
|       as long as it is different from the previous session. Session IDs are overwritten with each run.         |
|   2. User A                                                                                                    |
|       User A begins their userA.py program. They will be asked the session ID, a private key, a nonce (number  |
|       used once), a hidden value, and a payload. Once User A enters the required information, the calculations |
|       will be done automatically behind the scenes. Once this is done, the user will be prompted to press      |
|       ENTER once the second user confirms. This will play on a while loop until the program reads the correct  |
|       session ID. Wait until user B finishes step 3.                                                           |
|   3. User B                                                                                                    |
|       A second user, or a single tester, begins the userB.py program. They will be prompted to enter a         |
|       session ID, this should match session ID of user A, or else user B will be stuck in a loop. Once the     |
|       session IDs match, the program will run a verification check to ensure that the signature given by User  |
|       A is correct. If the check fails, debug information will be given, the mathmatical equations are on the  |
|       main README                                                                                              |
|   4. User A                                                                                                    |
|       User A hits enter once User B is finished. The program will use user B's variables to once again verify  |
|       the signature. Once the signature has passed, program A will print user B's signature and update the     |
|       dataTransfer.txt file                                                                                    |
|   5. User B                                                                                                    |
|       User B hits enter once User A is finished. The program runs one last check to verify that the data is    |
|       correct. Once this is complete, program B will print user A's signature                                  |
|                                                                                                                |
==================================================================================================================
                                          Variables and Permissions
==================================================================================================================
|                                                                                                                |
|   p - private key - used to encrypt the data. User B should not know this value                                |
|   r - nonce - Number-Used-Once - Any value that can not be repeated in the transaction. User B should not      |
|   know this value                                                                                              |
|   t - hidden value - Value used to obscure signature. User B should be able to deduce this value, only after   |
|   user A completes the transaction                                                                             |
|   m - payload - contains the data that will be transfered to user B. User B should have prior knowledge in     |
|   order to verify the public signature                                                                         |
|   G - elliptic curve point - A very large prime number used to make variables public                           |
|   P - public key - (pG) - A shared key used to verify the validity of a signature. User B should have prior    |
|   knowledge of this                                                                                            |
|   R - public nonce - (rG) - A shared nonce value. User B should be given this in the adaptor signature         |
|   T - public value - (tG) - A value used by both users. User B should be given this in the adaptor signature   |
|   s - signature - The value needed to complete the blockchain transaction. User B should deduce this value     |
|   after User A finishes the transaction                                                                        |
|   S - adapted signature - The distorted signature that can be shared. User B should be given this in the       |
|   adaptor signature                                                                                            |
|                                                                                                                |
==================================================================================================================