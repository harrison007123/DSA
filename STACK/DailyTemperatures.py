class Solution:
    def dailyTemperatures(self, temperatures):

        stack=[]
        result=[0]*len(temperatures)

        for i in range(len(temperatures)):

            while stack and temperatures[stack[-1]]<temperatures[i]:
                mid=stack.pop()
                right=i
                result[mid]=(right-mid)


            stack.append(i)


        return result
    