=============
    About
=============

  This folder contains my attempt at replicating the adaptor signature
  program.

================
    Contents
================

  adaptSigFunctions.py – Contains common functions to streamline userA.py and userB.py
  
  universalVars.py – A public file that contains the public variables used by both programs

  userA.py – A python file for the first user

  userA.txt – Saves the variables that userA inputs, meant to be private
     for userA. I made it because I was not sure if I wanted to move the
     second half of userA and userB's programs to seperate files

  userAtoB.txt - A public file where user A sends the variables needed to userB.
     This file contains the adaptor signature for user A. User B only has access 
     to the variables deemed public.

  userB.py – Contains the program for the second user

  userB.txt – Saves variables for the second user

  userBtoA.txt – Broadcasts variables from user B to user A

=============
    To-Do
=============
  
  1. Write verification of s' for userB
  2. Finish the second half of the code
  3. Decide what to do about txt documents