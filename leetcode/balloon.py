import collections
def max_balloon(text):
        counter = {}
        balloon = 'balloon'
        for c in text:
            if c not in counter:
                counter[c]=1
            else:
                counter[c]+=1    
        print(counter) 

        if any(c in counter for c in balloon):
            res =  min(counter['b'],counter['a'],counter['l']//2, counter['o']//2,counter['n'])
        else:
            return
        return res     


text = 'balloonballoonballoon'
print(max_balloon(text))   

