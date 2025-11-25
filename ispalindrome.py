def ispalindrome(str):
    StartIndex=0
    EndIndex=len(str)-1

    for x in str:
            if str[StartIndex] != str[EndIndex]:
                  return False
            return True
    
print(ispalindrome('racecar'))