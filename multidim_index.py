import numpy as np
array=np.array([[['A','B','C'],['D','E','F'],['G','H','I']],
                [['J','K','L'],['M','N','O'],['P','Q','R']],
                [['S','T','U'],['V','W','X'],['Y','Z','']]])

print(array[0,0,2]) #multidim index (layer,row,column)

#word using string concatenation

word=array[0,0,2]+array[0,0,0]+array[2,0,1]
print(word)