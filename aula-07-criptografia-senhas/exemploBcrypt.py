import bcrypt
import os
import sys
import getpass
from datetime import datetime
from zoneinfo import ZoneInfo

ARQUIVO_USUARIOS = 'usuarios.txt'
CUSTO_BCRYPT = 12


def salvar_usuario(nome_usuario: str, senha_bytes: bytes) -> None:
    
    salt = bcrypt.gensalt(rounds=CUSTO_BCRYPT)
    hash_senha = bcrypt.hashpw(senha_bytes, salt)
    data_hora = datetime.now(ZoneInfo("America/Sao_Paulo")).isoformat()

    linha = f"{nome_usuario}:{hash_senha.decode('utf-8')}:{data_hora}\n"
    with open(ARQUIVO_USUARIOS, 'a', encoding='utf-8') as arquivo:
        arquivo.write(linha)


def carregar_usuarios():    
    usuarios = {}
    if not os.path.exists(ARQUIVO_USUARIOS):
        return usuarios

    with open(ARQUIVO_USUARIOS, 'r', encoding='utf-8') as arquivo:
        for linha in arquivo:
            linha = linha.strip()
            if not linha:
                continue

            partes = linha.split(':')
            if len(partes) < 3:
                continue

            nome_usuario = partes[0]
            hash_str = partes[1]
            data_hora = ':'.join(partes[2:])
            usuarios[nome_usuario] = (hash_str.encode('utf-8'), data_hora)
    return usuarios


def cadastrar_usuario():
    print('\n=== Cadastro de Usuário ===')
    nome_usuario = input('Digite um nome de usuário: ').strip()
    if not nome_usuario:
        print('Nome de usuário inválido.')
        return

    usuarios = carregar_usuarios()
    if nome_usuario in usuarios:
        print('Usuário já existe. Escolha outro nome ou faça login.')
        return

    senha1 = getpass.getpass('Digite a senha: ')
    senha2 = getpass.getpass('Confirme a senha: ')
    if senha1 != senha2:
        print('As senhas não conferem. Tente novamente.')
        return
    if not senha1:
        print('Senha vazia não é permitida.')
        return

    salvar_usuario(nome_usuario, senha1.encode('utf-8'))
    print(f'Usuário "{nome_usuario}" cadastrado com sucesso.')


def fazer_login():
    print('\n=== Login ===')
    nome_usuario = input('Usuário: ').strip()
    senha = getpass.getpass('Senha: ')

    usuarios = carregar_usuarios()
    if nome_usuario not in usuarios:
        print('Usuário não encontrado.')
        return False

    hash_salvo, data_hora = usuarios[nome_usuario]
    try:
        senha_bytes = senha.encode('utf-8')
        if bcrypt.checkpw(senha_bytes, hash_salvo):
            print('Login bem-sucedido!')
            print(f'Usuário registrado em: {data_hora}')
            return True
        else:
            print('Senha incorreta.')
            return False
    except Exception as erro:
        print('Erro ao validar senha:', erro)
        return False


def principal():
    print('Bem-vindo ao Sistema!')

    while True:
        opcao = input('\nDeseja cadastrar um novo usuário? (s/n): ').strip().lower()
        if opcao in ('s', 'sim'):
            cadastrar_usuario()
            break
        elif opcao in ('n', 'nao', 'não'):
            break
        else:
            print('Opção inválida. Digite "s" para sim ou "n" para não.')

    entrar = input('\nDeseja entrar no sistema agora? (s/n): ').strip().lower()
    if entrar in ('s', 'sim'):
        sucesso = fazer_login()
        if sucesso:
            print('\nBem-vindo ao sistema! (Usuário Logadocom sucesso).')
        else:
            print('\nFalha no login. Execute o programa novamente para tentar de novo.')
    else:
        print('Ok — você pode rodar o programa novamente quando quiser fazer login.')


if __name__ == '__main__':
    try:
        principal()
    except KeyboardInterrupt:  #quando eu paro a execussão do programa de forma inesperada
        print('\nOperação cancelada pelo usuário.')
        sys.exit(0)



