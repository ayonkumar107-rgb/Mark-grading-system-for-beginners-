# মার্ক থেকে গ্রেড বের করার প্রোগ্রাম ------------------------

while True:
    try:     # Security Systrm.
        mark=int(input('Enter your mark: '))
    except ValueError:
        print('Type numbers!')
        continue
    if mark<0 or mark>100:        # Numbaring Security System
        print('Invalid number! Type 0-100')
        continue
#========== গ্রেড বের করার প্রোগ্রাম ==========#

    elif mark<33:
        print('Fail')
    elif mark>=33 and mark<=59:
        print('Pass')
    elif mark>=60 and mark<=69:
        print('A-')
    elif mark>=70 and mark<=79:
        print('A')
    else:
        print('A+')
#========== গ্রেড প্রোগ্রাম শেষ ============#

# প্রোগ্রাম শেষের নির্দেষনা

    a=input('Are you continue?(yes/no): ').lower()
    while a!='yes' and a!='no':
        print('Please type yes/no!')
        a=input('Are you continue?(yes/no): ')
    if a=='no':
        break        
