def participants(names):
    if names == "":
        return ""
    if len(names) == 1: 
        return names[0]
    elif len(names) >= 2:
        return ', '.join(names[:-1]) +" & " + names[-1]
    else:
        print("hello world")
        return  " & ".join(names)
