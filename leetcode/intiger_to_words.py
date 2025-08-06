def numberToWords(num):
    one_digit = {
    1: 'One',
    2: 'Two',
    3: 'Three',
    4: 'Four',
    5: 'Five',
    6: 'Six',
    7: 'Seven',
    8: 'Eight',
    9: 'Nine',
    10: 'Ten',
    11: 'Eleven',
    12: 'Twelve',
    13: 'Thirteen',
    14: 'Fourteen',
    15: 'Fifteen',
    16: 'Sixteen',
    17: 'Seventeen',
    18: 'Eighteen',
    19: 'Nineteen'
    }

    tens = {
    20: 'Twenty',
    30: 'Thirty',
    40: 'Forty',
    50: 'Fifty',
    60: 'Sixty',
    70: 'Seventy',
    80: 'Eighty',
    90: 'Ninety'
    }
    # 123,102,012,100,030
    def get_number(n):
        number = []
        hunderd = n // 100
        if hunderd:
            number.append(one_digit[hunderd] + ' Hundred')

        last2_digit = n % 100
        ten ,ones =  last2_digit // 10,last2_digit % 10
        print(ten,ones)
        if last2_digit > 20:
            number.append(tens[ten * 10])
            if ones:
                number.append(one_digit[ones])
        elif last2_digit:
            number.append(one_digit[last2_digit])
        return ' '.join(number)                     


    res = []
    x = ['', ' thousand', ' million', ' billion']
    i = 0

    while num:
        digit = num % 1000
        s = get_number(digit)

        if s:
            res.append(s + x[i])

        i+=1
        num = num // 1000
    res.reverse()
    return " ".join(res)         
    

num = 20
print(numberToWords(num))       

"One Million Two Hundred Thirty Four Thousand Five Hundred Sixty Seven"
'One million Two hunderd Thirty Four thousand Five hunderd Sixty Seven'
# One million Two hunderd Four thousand Five hunderd Seven
# One million Two hunderd Forty thousand Five hunderd Seventy