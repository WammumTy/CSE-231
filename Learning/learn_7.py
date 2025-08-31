def is_palindrome(s):
    s = s.lower()
    alphad = ""
    for ch in s:
        if ch.isalpha():
            alphad+= ch
    reverse = ""
    for c in alphad[::-1]:
        reverse += c
    print(alphad)
    print(reverse)
    if reverse == alphad:   
        return True
    else:
        return False


s_one = "A man, a plan, a canal, Panama!"
s_two = "The cat, quickly, ran under the table."

print(is_palindrome(s_two))  
    