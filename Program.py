print("============================")
print("CARD NUMBER CHECKER")
print("============================")
print(" ")
print("In case of less than 16 digits, fill the last remaining places")             # A 14 digit card can be entered as "xxxxxxxxxxxxxx00"...
print("with 0 to complete 16 total digits...")                                      # A 10 digit card can be entered as "xxxxxxxxxx000000"...
print(" ")
x = int(input("Enter your card number (Upto 16 digits) (No spaces/hypens): "))

# Number seperation logic...

a = x/1000000000000000                          # Every digit after the first one to be shifted after the decimal point...
ai = int(a)                                     # Dropping everything after the decimal point by converting float value into integer...  

if ai == 0 or ai > 9:                                                                                               # The first number would be zero or greater than 9 if the number is not 16 digits...     
    print(" ")
    print("============================")
    print(" ")                                                                                                      
    print("Enter a valid number! (only upto 16 digits)")                                                            # The rest of the app would only proceed if number is 16 digits...
    print(" ")                                                                                                       
    print("============================")                                                                            

else:
    b = x/100000000000000           # Every digit after the second one to be shifted after the decimal point...
    bix = int(b)                    # Dropping everything after the decimal point by converting float value into integer...
    bi = bix%10                     # Taking in the remainder obtained from division of the new number by 10... And we get the second number...

    # Same loop repeated until all 16 digits are found... "Shifting" the decimal to the left everytime to extract a number...

    c = x/10000000000000
    cix = int(c)
    ci = cix%10

    d = x/1000000000000
    dix = int(d)
    di = dix%10

    e = x/100000000000
    eix = int(e)
    ei = eix%10

    f = x/10000000000
    fix = int(f)
    fi = fix%10

    g = x/1000000000
    gix = int(g)
    gi = gix%10

    h = x/100000000
    hix = int(h)
    hi = hix%10

    i = x/10000000
    iix = int(i)
    ii = iix%10

    j = x/1000000
    jix = int(j)
    ji = jix%10

    k = x/100000
    kix = int(k)
    ki = kix%10

    l = x/10000
    lix = int(l)
    li = lix%10

    m = x/1000
    mix = int(m)
    mi = mix%10

    n = x/100
    nix = int(n)
    ni = nix%10

    o = x/10
    oix = int(o)
    oi = oix%10
    
    pi = x%10                       # Since last digit is the direct remainder from the division of the whole number by 10, direct extraction is possible...

    print(" ")
    print("============================")
    print("Card Number: ", ai, bi, ci, di, ei, fi, gi, hi, ii, ji, ki, li, mi, ni, oi, pi)
    print(" ")

    # Luhn algorithm check...

    oi = 2*oi               # Doubling every 2nd digit from the right side... (o, m, k, i, g, e, c, a)
    mi = 2*mi
    ki = 2*ki
    ii = 2*ii
    gi = 2*gi
    ei = 2*ei
    ci = 2*ci
    ai = 2*ai

    if oi >= 10:            # If the doubled digit is greater than 9, subtract 9 from it...
        oi = oi - 9
    
    if mi >= 10:
        mi = mi - 9
    
    if ki >= 10:
        ki = ki - 9
    
    if ii >= 10:
        ii = ii - 9
    
    if gi >= 10:
        gi = gi - 9

    if ei >= 10:
        ei = ei - 9
    
    if ci >= 10:
        ci = ci - 9

    if ai >= 10:
        ai = ai - 9

    xx = ai + bi + ci + di + ei + fi + gi + hi + ii + ji + ki + li + mi + ni + oi + pi          # Adding all the digits together...

    if xx % 10 == 0:                            # If xx is divisible by 10, card number is valid...
        
        print("Card Number Status: VALID")
        print("============================")

    else:
        print("Card Number Status: INVALID/UNKNOWN")
        print("============================")

