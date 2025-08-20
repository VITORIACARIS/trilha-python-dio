menu = """

[u] Cadastrar Usuário
[c] Criar Conta Corrente
[d] Depositar
[s] Sacar
[e] Extrato
[q] Sair

=> """

# Listas globais
usuarios = []
contas = []
numero_conta = 1  # Sequencial de contas

# Função de cadastro de usuário
def cadastrar_usuario(nome, data_nascimento, cpf, endereco):
    cpf_numeros = re.sub(r"\D", "", cpf)  # Remove tudo que não é número

    for usuario in usuarios:
        if usuario["cpf"] == cpf_numeros:
            print(f"Erro: CPF {cpf_numeros} já cadastrado!")
            return False

    novo_usuario = {
        "nome": nome,
        "data_nascimento": data_nascimento,
        "cpf": cpf_numeros,
        "endereco": endereco
    }

    usuarios.append(novo_usuario)
    print(f"Usuário {nome} cadastrado com sucesso!")
    return True

# Função para criar conta corrente
def criar_conta_corrente(cpf):
    global numero_conta

    cpf_numeros = re.sub(r"\D", "", cpf)

    # Verifica se usuário existe
    usuario = None
    for u in usuarios:
        if u["cpf"] == cpf_numeros:
            usuario = u
            break

    if usuario is None:
        print("Erro: Usuário não encontrado. Cadastre o usuário antes de criar a conta.")
        return None

    conta = {
        "agencia": "0001",
        "numero": numero_conta,
        "usuario": usuario
    }
    contas.append(conta)
    numero_conta += 1
    print(f"Conta criada com sucesso! Agência: {conta['agencia']} | Conta: {conta['numero']} | Usuário: {usuario['nome']}")
    return conta

# Função de saque
def realizar_saque(*, saldo, valor, extrato, limite, numero_saques, limite_saques):
    excedeu_saldo = valor > saldo
    excedeu_limite = valor > limite
    excedeu_saques = numero_saques >= limite_saques

    if excedeu_saldo:
        print("Operação falhou! Você não tem saldo suficiente.")
    elif excedeu_limite:
        print("Operação falhou! O valor do saque excede o limite.")
    elif excedeu_saques:
        print("Operação falhou! Número máximo de saques excedido.")
    elif valor <= 0:
        print("Operação falhou! O valor informado é inválido.")
    else:
        saldo -= valor
        extrato += f"Saque: R$ {valor:.2f}\n"
        numero_saques += 1
    return saldo, extrato, numero_saques

# Função de depósito
def realizar_deposito(saldo, valor, extrato, /):
    if valor > 0:
        saldo += valor
        extrato += f"Depósito: R$ {valor:.2f}\n"
    else:
        print("Operação falhou! O valor informado é inválido.")
    return saldo, extrato

# Função de extrato com saldo 
def exibir_extrato(saldo, *, extrato):
    print("\n================ EXTRATO ================")
    if extrato:
        print(extrato)
    else:
        print("Não foram realizadas movimentações.")
    print(f"\nSaldo: R$ {saldo:.2f}")
    print("==========================================")

# Limites
LIMITE_SAQUES = 3
LIMITE_VALOR_SAQUE = 500

# Usuário ativo
usuario_ativo = None
saldo = 0.0
extrato = ""
numero_saques = 0

while True:
    opcao = input(menu)

    if opcao == "u":
        nome = input("Nome: ")
        data_nascimento = input("Data de nascimento (dd/mm/aaaa): ")
        cpf = input("CPF: ")
        endereco = input("Endereço (logradouro, número, bairro, cidade/UF): ")
        cadastrar_usuario(nome, data_nascimento, cpf, endereco)

    elif opcao == "c":
        cpf = input("Informe o CPF do usuário para criar a conta: ")
        criar_conta_corrente(cpf)

    elif opcao == "d":
        valor = float(input("Informe o valor do depósito: "))
        saldo, extrato = realizar_deposito(saldo, valor, extrato)

    elif opcao == "s":
        valor = float(input("Informe o valor do saque: "))
        saldo, extrato, numero_saques = realizar_saque(
            saldo=saldo,
            valor=valor,
            extrato=extrato,
            limite=LIMITE_VALOR_SAQUE,
            numero_saques=numero_saques,
            limite_saques=LIMITE_SAQUES
        )

    elif opcao == "e":
        exibir_extrato(saldo, extrato=extrato)

    elif opcao == "q":
        break

    else:
        print("Operação inválida, por favor selecione novamente a operação desejada.")
