#Q.2 Write a Python program to construct the following pattern, using a nested for loop.

def pyramid(N, st='*'):
    for i in range (1,N+1):
        print(st * i)      
        
def pyramid_2(N,st='*'):            
    for i in range (N,0,-1):
        print(st * i)     
           
def Combined_pyramid(N, st='*'):
    pyramid(N,st)    
    pyramid_2(N,st)         
Combined_pyramid(5)
