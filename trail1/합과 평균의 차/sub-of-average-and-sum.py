a, b, c = map(int, input().split())
arr = [a, b, c]
total = sum(arr)
avg = sum(arr)/len(arr)
print(total)
print(int(avg))
print(total - int(avg))
