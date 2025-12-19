from time import sleep
temp=int(input("Tempo de espera:"))
nm=0
for x in range(0,temp+1):
    sleep(1)
    print(temp-x)
    nm+=1
    if nm==temp+1:
        print("Lançar!")
        sleep(1)
        print(f"HE HE  HE  HA")