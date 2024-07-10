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
|                                                                                                                |
|       ...                                                                                                      |
|                                                                                                                |
==================================================================================================================