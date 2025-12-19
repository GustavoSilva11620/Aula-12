from random import randint
from time import sleep
soco1=randint(1,5)
vidal1=15
vidal2=15
print("HOJE VAMOS FAZER UMAAA LUTA ENTRE JGDR 1 E JGDR2 !!!!!!! "
      "VAMOS COMEÇAR")


while vidal1>0 or vidal2>0:
    soco1=randint(1,5)
    soco2=randint(1,5)
    vidal1-=soco1
    sleep(1)
    print(f"jogador um levou um soco de {soco1} de dano!! O personagem esta a {vidal1}!! \n")
    if vidal2<=0:
        print(f"jogador um venceu!!!")

        for _ in range(3):
            sleep(1)
            print(".", end="", flush=True)
        sleep(2)
        print("jogador um- GG Wp seu bot kakakakakka")
        break
    vidal2-=soco2
    sleep(1)
    print(f"jogador dois levou um soco de {soco2} de dano!! O personagem esta a {vidal2}!! \n")
    if vidal1<=0:
        print(f"jogador dois venceu!!!")
        for _ in range(3):
            sleep(1)
            print(".", end="", flush=True)
        sleep(3)
        print("jogador dois- GG Wp seu bot kakakakakka")
        break