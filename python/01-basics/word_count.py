def word_count():
    text = "Coffee fuels morning code, and code fuels afternoon coffee. Every bug teaches patience, and every fix brings relief. Good code is clear code, simple code, and tested code. Write small tests, read logs carefully, keep notes handy, and ship clean work. Team chats share tips, notes, and fixes so everyone learns faster."
    text=text.lower()
    for ch in ".!?,":
        text=text.replace(ch, "")
    words=text.split()
    counts={}

    for w in words:
        if w in counts:
            counts[w]+=1
        else:
            counts[w]=1

    items=sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))
    for word,n in items[:10]:
        print(word,":",n)
    
word_count()
