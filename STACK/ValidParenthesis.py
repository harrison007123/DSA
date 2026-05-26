class VP:
    def isValid(self, s: str) -> bool:
        hashmap={')':'(','}':'{',']':'['}

        stack=[]
        for i,val in enumerate(s):
            if stack and val in hashmap:
                top=stack.pop()
                if hashmap[val]!=top:
                    return False


            else:
                stack.append(val)

        return not stack