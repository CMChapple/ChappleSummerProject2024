
==================================================================================================================
	                                              This Project
==================================================================================================================
|                                                                                                                |
|  Hello, as the name implies this project was written by me, Chris Chapple, during my 2024 summer internship at |
|  The University of Notre Dame's Center for Research Computing's Blockchain Lab. This project replicates the    |
|  adaptor signature process which is used to allow trustless blockchain transactions. The equations are not my  |
|  own, and this project is meant as an artifact to prove my knowledge of programming, as well as cybersecurity  |
|  and blockchain interoperability.                                                                              |
|                                                                                                                |
==================================================================================================================
                                              Adaptor Signatures
	                                                  Theory
==================================================================================================================
|                                                                                                                |
|  Adaptor signatures are a type of atomic swap, which means that one part of a transaction cannot occur without |
|  triggering the second half.This ensures nonrepudiation in the transaction. Once user A claims their currency, |
|  they can not stop user B from accepting payment. Blockchain transactions, like most transactions, require     |
|  signatures to validate. The signature adaptor works by allowing user A to distort their signature and then    |
|  allow user B to confirm that the signature is valid, using a zero knowledge proof, and to create their own    |
|  distorted signature using the same equation all without knowing the actual equation. Since user A knows the   |
|  equation, they can decrypt user B's signature, but as the transaction is on the blockchain, they must do so   |
|  publicly. User B can see the public broadcast, and now knows their own encrypted and decrypted signature, and |
|  can use the difference to decrypt user A's signature and complete their half of the transaction.              |
|                                                                                                                |
==================================================================================================================
                                              Adaptor Signatures
	                                                  Math
==================================================================================================================
|                                                                                                                |
|  Once again, I cannot take any credit for the following section. The formula was found on an article from      |
|  Bitcoin Optech, titled "Adaptor signatures".                                                                  |
|  Link on the line below.                                                                                       |
|  https://bitcoinops.org/en/topics/adaptor-signatures/                                                          |
|                                                                                                                |
|  "In the following example, we assume the use of BIP340 schnorr signatures. We use lowercase variables for     |
|   scalars and uppercase variables for elliptic curve points. We represent concatenation with || and the hash   |
|   function with H().                                                                                           |
|                                                                                                                |
|  "Alice creates a valid signature commitment (s) for the transaction paying Bob (m) using her private key (p), |
|   which corresponds to her public key (P = pG). She also uses a private random nonce (r), a hidden value (t),  |
|   and the elliptic curve points for them (R = rG, T = tG):                                                     |
|   s = r + t + H(R + T || P || m) * p                                                                           |
|                                                                                                                |
|  "She subtracts t from the signature commitment to produce a signature adaptor:                                |
|   s' = s - t                                                                                                   |
|                                                                                                                |
|  "She gives Bob the adaptor, which consists of the following data:                                             |
|   s', R, T                                                                                                     |
|                                                                                                                |
|  "Bob can verify the adaptor:                                                                                  |
|   s' * G ?= R + H(R + T || P || m) * P                                                                         |
|                                                                                                                |
|  "But the adaptor is not a valid BIP340 signature. For a valid signature, BIP340 expects x and Y, using them   |
|   with the expression:                                                                                         |
|   x * G ?= Y + H(Y || P || m) * P                                                                              |
|   However, If Bob sets Y = R so that it matches the s' he received in the adaptor, then BIP340 is going to     |
|   fail on H(R || P || m) since Alice computed her hash with H(R + T || P || m). If Bob sets Y = R + T so that  |
|   it matches H(R + T || P || m), BIP340 is going to fail on the initial Y since Bob is providing R + T rather  |
|   than the needed R.                                                                                           |
|                                                                                                                |
|   "Therefore Bob can’t use the adaptor as a BIP340 signature. However, he can create his own adaptor using it. |
|    This is similar to the signature Alice created but Bob doesn’t commit to t here, since Bob doesn’t know     |
|    that value. All variables here except T are different for Bob than they were for Alice:                     |
|    s = r + H(R + T || P || m) * p                                                                              |
|                                                                                                                |
|   "Unlike Alice, Bob doesn’t need to tweak his signature. Bob’s signature commitment s is not a part of a      |
|    valid signature because it commits to r and R + T, which won’t pass BIP340 verification for the same        |
|    reasons previously described. To be valid, the signature needs to commit to r + t and R + T, which Bob      |
|    can’t produce since he doesn’t know t. Bob gives Alice his adaptor:                                         |
|    s, R, T                                                                                                     |
|                                                                                                                |
|   "Alice already knew T, but (s, R, T) is a standard signature adaptor so we use its full form. Alice can      |
|    produce a signature from that adaptor using the hidden t value that only she knows so far:                  |
|    (s + t) * G ?= R + T + H(R + T || P || m) * P                                                               |
|                                                                                                                |
|   "Alice uses the signature to broadcast Bob’s transaction that pays her. When Bob sees (s + t) onchain, he    |
|    can learn the value of t:                                                                                   |
|    t = (s + t) - s                                                                                             |
|                                                                                                                |
|   "He can then use t to solve the adaptor Alice gave him earlier:                                              |
|    (s' + t) * G ?= R + T + H(R + T || P || m) * P                                                              |
|    Bob uses that signature to broadcast the transaction Alice originally gave him."                            |
|                                                                                                                |
==================================================================================================================
                                              Theory Folder
==================================================================================================================
|                                                                                                                |
|   This folder contains the theoretical programs. These are more user friendly and showcase how to use the      |
|   software and what the software does. However, it is not intended to be optimized or used in any practical    |
|   purpose. A more in depth README.txt will be available in that folder to explain how to use it and what each  |
|   file does.                                                                                                   |
|                                                                                                                |
|   A more optimized folder will be available in a later version.                                                |
==================================================================================================================