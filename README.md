# Card-Number-Checker
Checks if card numbers entered are valid or not

Supports up to 16 digit card numbers
In case of less than 16 digits, fill the last remaining places with 0 to complete 16 total digits

Example: 1. A 14 digit card can be entered as "xxxxxxxxxxxxxx00"...
         2. A 10 digit card can be entered as "xxxxxxxxxx000000"...

The program uses Luhn Algorithm in order to validate the card number's authenticity
Thus card numbers not following the Luhn Algorithm cannot be verified using this program

This program only verifies if the card number follows the algorithm and hence considers the number valid
It cannot verify if the card is working or blocked
