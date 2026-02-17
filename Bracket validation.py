class solution:
    def is_valid(self,s):
        stack=[]
        pair={
            ")":"(","}":"{","]":"["
        }
        for i in s:
            if i=="(" or i=="{" or i=="[" :
                stack.append(i)
            else:
                if not stack or stack[-1]!=pair[i]:
                    print(False)
                    print("missing: ",pair[i])
                    break
                stack.pop()
        else:     
            if stack :
                print(False)
                print("missing:",i)
            else:
                print(True)
if __name__ == "__main__":    
    s = input("Enter a string of parentheses: ")
    solution = solution()
    solution.is_valid(s)    
    

