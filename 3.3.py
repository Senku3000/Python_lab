def process_reverse(s1, s2):
    def print_rev(s):
        if len(s) == 0:
            return
        print(s[-1])
        print_rev(s[:-1])

    is_reverse = s1 == s2[::-1]
    print(f"Are they reverses? {is_reverse}")
    print("Characters in reverse:")
    print_rev(s1)
process_reverse('racecar', 'racecar')

def count_vowels(s):
    if not s:
        return 0
    vowels = "aeiouAEIOU"
    count = 1 if s[0] in vowels else 0
    return count + count_vowels(s[1:])
print('Alohomora:', count_vowels('Alohomora'))

def check_relation(s):
    length = len(s)
    if length <= 0:
        return "Length must be greater than 0"
    num_printed = length
    return f"len: {length}, num: {num_printed} (Direct 1:1 relationship)"
print(check_relation('Senku'))