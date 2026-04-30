def bubble_short(arr):
    n=len(arr)
    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j] < arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr
            
#input jumlah data
n = int(input("Masukan jumlah data: "))
data = []

 #input satu per satu
for i in range(n):
    angka = int(input(f"masukan angka ke-{i+1}: "))
    data.append(angka)

print("Data sebelum sorting:", data)

#proses
hasil = bubble_short(data)

print("Data setelah sorting:", hasil)