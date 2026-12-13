def text_count(text):
    text = text.lower()
    
    for i in range(ord('а'), ord('а')+34):
        c = text.count(chr(i))
        
        if c:
            print(f"{chr(i)} - {c}")

text = input()

text_count(text)