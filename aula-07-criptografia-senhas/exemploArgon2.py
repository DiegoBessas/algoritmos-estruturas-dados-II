#!/usr/bin/env python3
"""Exemplo de hashing de senhas usando Argon2 (argon2-cffi).

Formato do arquivo de usuários: usuarios_argon2.txt
Cada linha: nome_usuario:hash_argon2:timestamp
O hash armazenado é a string produzida por PasswordHasher.hash()
"""

import os
import sys
import getpass
from datetime import datetime
from zoneinfo import ZoneInfo

from argon2 import PasswordHasher, exceptions

ARQUIVO_USUARIOS = 'usuarios_argon2.txt'
PH = PasswordHasher(time_cost=2, memory_cost=102400, parallelism=8)


def salvar_usuario(nome_usuario: str, senha_str: str) -> None:
    hash_senha = PH.hash(senha_str)
    data_hora = datetime.now(ZoneInfo("America/Sao_Paulo")).isoformat()
    linha = f"{nome_usuario}:{hash_senha}:{data_hora}\n"
    with open(ARQUIVO_USUARIOS, 'a', encoding='utf-8') as f:
        f.write(linha)


def carregar_usuarios():
    usuarios = {}
    if not os.path.exists(ARQUIVO_USUARIOS):
        return usuarios
    with open(ARQUIVO_USUARIOS, 'r', encoding='utf-8') as f:
        for linha in f:
            linha = linha.strip()
            if not linha:
                continue
            partes = linha.split(':')
            if len(partes) < 3:
                continue
            nome = partes[0]
            hash_str = partes[1]
            data_hora = ':'.join(partes[2:])
            usuarios[nome] = (hash_str, data_hora)
    return usuarios


def cadastrar_usuario():
    print('\n=== Cadastro de Usuário (Argon2) ===')
    nome = input('Digite um nome de usuário: ').strip()
    if not nome:
        print('Nome de usuário inválido.')
        return
    usuarios = carregar_usuarios()
    if nome in usuarios:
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
    salvar_usuario(nome, senha1)
    print(f'Usuário "{nome}" cadastrado com sucesso.')


def fazer_login():
    print('\n=== Login (Argon2) ===')
    nome = input('Usuário: ').strip()
    senha = getpass.getpass('Senha: ')
    usuarios = carregar_usuarios()
    if nome not in usuarios:
        print('Usuário não encontrado.')
        return False
    hash_salvo, data_hora = usuarios[nome]
    try:
        if PH.verify(hash_salvo, senha):
            # opcional: rehash se parâmetros mudaram
            try:
                if PH.check_needs_rehash(hash_salvo):
                    novo_hash = PH.hash(senha)
                    # atualizar no arquivo: simples estratégia de reescrever todo o arquivo
                    all_users = carregar_usuarios()
                    all_users[nome] = (novo_hash, data_hora)
                    with open(ARQUIVO_USUARIOS, 'w', encoding='utf-8') as f:
                        for u, (h, t) in all_users.items():
                            f.write(f"{u}:{h}:{t}\n")
            except Exception:
                pass
            print('Login bem-sucedido!')
            print(f'Usuário registrado em: {data_hora}')
            return True
        else:
            print('Senha incorreta.')
            return False
    except exceptions.VerifyMismatchError:
        print('Senha incorreta.')
        return False
    except Exception as e:
        print('Erro ao validar senha:', e)
        return False


def principal():
    print('Bem-vindo ao Sistema (Argon2)!')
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
            print('\nBem-vindo ao sistema! (Usuário logado com sucesso).')
        else:
            print('\nFalha no login. Execute o programa novamente para tentar de novo.')
    else:
        print('Ok — você pode rodar o programa novamente quando quiser fazer login.')


if __name__ == '__main__':
    try:
        principal()
    except KeyboardInterrupt:
        print('\nOperação cancelada pelo usuário.')
        sys.exit(0)
