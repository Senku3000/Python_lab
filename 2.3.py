

password = input('enter password:')
mail = input('enter mail:')
def has_lower_upper(password):
    #ascii val of a-z = 97 to 122
    #ascii val of A-Z = 65 to 90
    upper, lower = False, False
    for i in password:
        foo = ord(i)
        if foo >= 97 and foo <= 122:
            lower = True
        elif foo >= 65 and foo <= 90:
            upper = True
        if lower and upper:
            return True
    return False


def has_digit(password):
    n = '1234567890' 
    for i in password:
        if i in n:
            return True
    return False

def has_special(password):
    s = '!@#$%^&*():{}|<>"'
    for i in password:
        if i in s:
            return True
    return False
        

def valid_mail(mail):
    s1 = '@sastra.ac.in'
    s2 = '@sastra.edu'
    l1, l2 = len(s1), len(s2)
    n = len(mail)
    return mail[n - l1:] == s1 or mail[n - l2:] == s2

if len(password) < 8:
    print('weak')
elif has_lower_upper(password) and has_digit(password) and has_special(password):
    print('strong password')
else:
    print('moderate')

if valid_mail(mail):
    print('valid mail')
else:
    print('invalid mail')