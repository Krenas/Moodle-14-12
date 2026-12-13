def text_count(text):
    text = text.lower()
    
    for i in range(ord('а'), ord('а')+34):
        c = 0
        
        for j in text:
            if j == chr(i):
                c += 1
        
        if c:
            print(f"{chr(i)} - {c}")

text = input()

text_count(text)