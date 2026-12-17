class MinStack(object):

    def __init__(self):
        self.stack=[]
        self.Minstack=[]
        

    def push(self, value):
        """
        :type value: int
        :rtype: None
        """
        self.stack.append(value)

        if self.Minstack:
            self.Minstack.append(min(self.Minstack[-1],value))
        else:
            self.Minstack.append(value)




        

    def pop(self):
        """
        :rtype: None
        """
        if self.stack:
            self.stack.pop()
            self.Minstack.pop()

        

    def top(self):
        """
        :rtype: int
        """
        if self.stack:
            
            return self.stack[-1]

        

    def getMin(self):
        """
        :rtype: int
        """
        if self.Minstack:
            return self.Minstack[-1]




        


