import random

CORES = ["P", "B", "V", "A", "R", "L"]
TENTATIVAS = 10
TAMANHO_CODE = 4

def geracao_code():
    code = []

    for i in range (TAMANHO_CODE):
        cor = random.choice(CORES)
        code.append(cor)
    
    return code

def adivinha_code():
    while True:
        adivinha = input("Adivinhe: ").upper().split(" ")

        if len(adivinha) != TAMANHO_CODE:
            print(f"Você precisa chutar {TAMANHO_CODE} cores.")
            continue

        for cor in adivinha:
            if cor not in CORES:
                print("Cor inválida: {cor}. Tente novamente.")
                break
        else:
            break

    return adivinha

def check_code(adivinha, code_real):
    contador_cores = {}
    posi_correta = 0
    posi_incorreta = 0

    for cor in code_real:
        if cor not in contador_cores:
            contador_cores[cor] = 0
        contador_cores[cor] += 1

    for adivinha_cor, cor_real in zip(adivinha, code_real):
        if adivinha_cor == cor_real:
            posi_correta += 1
            contador_cores[adivinha_cor] -= 1
    
    for adivinha_cor, cor_real in zip(adivinha, code_real):
        if adivinha_cor in contador_cores and contador_cores[adivinha_cor] > 0:
            posi_incorreta += 1
            contador_cores[adivinha_cor] -= 1

    return posi_correta, posi_incorreta

def jogo():
    print(f"Seja bem-vindo(a) ao MasterMind! Você têm {TENTATIVAS} tentativas para acertas a combinação... ")
    print("As cores válidas são:", *CORES)
    print(f"Não se esqueça: sua combinação precisa ter {TAMANHO_CODE} cores")

    code = geracao_code()
    for tentativas in range (1, TENTATIVAS + 1):
        adivinha = adivinha_code()
        posi_correta, posi_incorreta = check_code(adivinha, code)

        if posi_correta == TAMANHO_CODE:
            print(f"Você acertou a combinação em {tentativas} tentativas, parabéns!")
            break

        print(f"Posições corretas: {posi_correta} / posições incorretas: {posi_incorreta}")

    else:
        print("Suas tentativas acabaram... a combinação era:", *code)


if __name__ == "__main__":
    jogo()