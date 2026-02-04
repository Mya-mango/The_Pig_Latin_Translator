def pig_latin(word):
    vowels = "aeiou"
    if word[0].lower() in vowels:
        return(word+"ay")
    else:
        for index, letter in enumerate(word):
            if letter.lower()in vowels:
                return(word[index:]+word[:index]+"ay")
        return(word +"ay")
    

sentence = input("Enter a sentence ")
words = sentence.split()
pig_latin_words = [pig_latin(word)for word in words]
pig_latin_sentence = " ".join(pig_latin_words)
print(pig_latin_sentence)
        


        
    
    
   
