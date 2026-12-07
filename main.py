print([n for n in range(2,50) if all(n%i for i in range(2,int(n**.5)+1))])
