def generaPares(limite):
	num=1


	while num<limite:
		yield num*2
		num+=1

devuelvepares=generaPares(10)

print(next(devuelvepares))

print("aqui prodria ir mas codigo... ")

print (next(devuelvepares))

print("aqui prodria ir mas codigo... ")

print (next(devuelvepares))
