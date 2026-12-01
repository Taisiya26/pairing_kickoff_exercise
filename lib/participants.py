def participants(names):
    if len(names) > 2:
        return ', '.join(names[:-1]) +" & " + names[-1]
    else:
       return  " & ".join(names)
  
  
    
    
   

