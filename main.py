import textwrap
from datetime import datetime

# --- Configurações de Estilo ---
LIMITE_SAQUES = 3
AGENCIA = "0001"
MARCADOR = "=" * 40
SUCESSO = " [✓] "
ERRO = " [!] "

def menu():
    menu_text = f"""
    {MARCADOR}
    { "SISTEMA BANCÁRIO PY".center(40) }
    {MARCADOR}
    [d]  Depositar
    [s]  Sacar
    [e]  Extrato
    [nu] Novo Usuário
    [nc] Nova Conta
    [lc] Listar Contas
    [q]  Sair
    => """
    return input(textwrap.dedent(menu_text)).lower()

def depositar(saldo, valor, extrato, /):
    """
    Argumentos: positional-only (saldo, valor, extrato)
    """
    if valor > 0:
        saldo += valor
        data_hora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        extrato += f"[{data_hora}] Depósito: R$ {valor:>.2f}\n"
        print(f"\n{SUCESSO}Depósito de R$ {valor:.2f} realizado!")
    else:
        print(f"\n{ERRO}Valor inválido para depósito.")
    
    return saldo, extrato

def sacar(*, saldo, valor, extrato, limite, numero_saques, limite_saques):
    """
    Argumentos: keyword-only
    """
    excedeu_saldo = valor > saldo
    excedeu_limite = valor > limite
    excedeu_saques = numero_saques >= limite_saques

    if excedeu_saldo:
        print(f"\n{ERRO}Saldo insuficiente.")
    elif excedeu_limite:
        print(f"\n{ERRO}O valor do saque excede o limite permitido.")
    elif excedeu_saques:
        print(f"\n{ERRO}Limite diário de saques atingido.")
    elif valor > 0:
        saldo -= valor
        data_hora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        extrato += f"[{data_hora}] Saque:    R$ {valor:>.2f}\n"
        numero_saques += 1
        print(f"\n{SUCESSO}Saque de R$ {valor:.2f} concluído!")
    else:
        print(f"\n{ERRO}Valor informado é inválido.")

    return saldo, extrato, numero_saques

def exibir_extrato(saldo, /, *, extrato):
    """
    Misto: positional-only (saldo) e keyword-only (extrato)
    """
    print(f"\n{MARCADOR}")
    print(" EXTRATO DETALHADO ".center(40, "="))
    print("Sem movimentações." if not extrato else extrato)
    print(f"\nSaldo Atual: R$ {saldo:.2f}")
    print(f"{MARCADOR}")

def criar_usuario(usuarios):
    cpf = input("CPF (apenas números): ").strip().replace(".", "").replace("-", "")
    usuario_existente = next((u for u in usuarios if u["cpf"] == cpf), None)

    if usuario_existente:
        print(f"\n{ERRO}Usuário já cadastrado com este CPF.")
        return

    nome = input("Nome completo: ")
    data_nascimento = input("Data de nascimento (dd/mm/aaaa): ")
    endereco = input("Endereço (Logradouro, nº - Bairro - Cidade/UF): ")

    usuarios.append({
        "nome": nome, 
        "data_nascimento": data_nascimento, 
        "cpf": cpf, 
        "endereco": endereco
    })
    print(f"\n{SUCESSO}Usuário {nome} cadastrado!")

def criar_conta(agencia, numero_conta, usuarios):
    cpf = input("CPF do titular: ")
    usuario = next((u for u in usuarios if u["cpf"] == cpf), None)

    if usuario:
        print(f"\n{SUCESSO}Conta #{numero_conta} criada com sucesso!")
        return {"agencia": agencia, "numero_conta": numero_conta, "usuario": usuario}

    print(f"\n{ERRO}Usuário não encontrado. Crie o usuário antes de abrir a conta.")

def listar_contas(contas):
    if not contas:
        print(f"\n{ERRO}Nenhuma conta registrada no sistema.")
        return
        
    for conta in contas:
        resumo = f"""\
            Agência: {conta['agencia']}
            C/C:     {conta['numero_conta']}
            Titular: {conta['usuario']['nome']}
        """
        print("-" * 30)
        print(textwrap.dedent(resumo))

def main():
    saldo = 0
    limite = 500
    extrato = ""
    numero_saques = 0
    usuarios = []
    contas = []

    while True:
        opcao = menu()

        if opcao == "d":
            try:
                valor = float(input("Valor do depósito: R$ "))
                saldo, extrato = depositar(saldo, valor, extrato)
            except ValueError:
                print(f"\n{ERRO}Entrada inválida. Digite um número.")

        elif opcao == "s":
            try:
                valor = float(input("Valor do saque: R$ "))
                saldo, extrato, numero_saques = sacar(
                    saldo=saldo, valor=valor, extrato=extrato,
                    limite=limite, numero_saques=numero_saques, limite_saques=LIMITE_SAQUES
                )
            except ValueError:
                print(f"\n{ERRO}Entrada inválida. Digite um número.")

        elif opcao == "e":
            exibir_extrato(saldo, extrato=extrato)

        elif opcao == "nu":
            criar_usuario(usuarios)

        elif opcao == "nc":
            n_conta = len(contas) + 1
            conta = criar_conta(AGENCIA, n_conta, usuarios)
            if conta:
                contas.append(conta)

        elif opcao == "lc":
            listar_contas(contas)

        elif opcao == "q":
            print("\nEncerrando sistema. Até logo!")
            break

if __name__ == "__main__":
    main()