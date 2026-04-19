class Roman:
    def __init__(self, number):
        self.number = number
    def roman(self):
        romannumbers = [
            (1000 , "M"), (500 , "D"), 
            (100 , "C"), (50 , "L"), 
            (10 , "X"), (5 , "V"), 
            (1 , "I")
            ]
        answer = ""
        num = self.number
        for value, symbol in romannumbers:
            while num >= value:
                answer += symbol
                num -= value

        return answer
        
num = int(input("Enter a number: "))
convert = Roman(num)
print("Roman numeral:", convert.roman())