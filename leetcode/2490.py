# 2490. Circular Sentence

def isCircularSentence(sentence):
    """
    :type sentence: str
    :rtype: bool
    """
    sentence = sentence.split()
    print(sentence)

    if len(sentence) == 1:
        if sentence[0][0] == sentence[0][-1]:
            return True
        
        return False

    s = []

    for word in sentence:

        if len(s) > 0:
            if s[-1][-1] != word[0]:
                return False
            
        s.append(word) 

    return s[-1][-1] == s[0][0] 



def process_sentence(sentence):
    words = sentence.split()
    print(words)

    if len(words) == 1:
        return words[0][0] == words[0][-1]

    for i in range(len(words)):
        # Compare the last character of the current word with the first character of the next word
        if words[i][-1] != words[(i + 1) % len(words)][0]:
            return False

    return True


sentence = "leetcode exercises sound delightful"
# print(isCircularSentence(sentence))
print(process_sentence(sentence))