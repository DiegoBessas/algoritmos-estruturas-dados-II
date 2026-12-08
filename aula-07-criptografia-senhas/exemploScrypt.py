#!/usr/bin/env python3
"""Exemplo de hashing de senhas usando scrypt.

Formato do arquivo de usuários: usuarios_scrypt.txt
Cada linha: nome_usuario:saltsalt$hashhash:timestamp
(salt e hash codificados em base64, separados por '$' dentro do campo de hash)
"""

import hashlib
import os
import sys
import getpass
import base64
import secrets
from datetime import datetime
from zoneinfo import ZoneInfo

ARQUIVO_USUARIOS = 'usuarios_scrypt.txt'
SCRYPT_N = 2**14
SCRYPT_R = 8
SCRYPT_P = 1
SALT_LEN = 16


def salvar_usuario(nome_usuario: str, senha_bytes: bytes) -> None:
    salt = os.urandom(SALT_LEN)
    chave = hashlib.scrypt(senha_bytes, salt=salt, n=SCRYPT_N, r=SCRYPT_R, p=SCRYPT_P)
    salt_b64 = base64.b64encode(salt).decode('utf-8')
    chave_b64 = base64.b64encode(chave).decode('utf-8')
    hash_armazenado = f"{salt_b64}${chave_b64}"
    data_hora = datetime.now(ZoneInfo("America/Sao_Paulo")).isoformat()
    linha = f"{nome_usuario}:{hash_armazenado}:{data_hora}\n"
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
    print('\n=== Cadastro de Usuário (scrypt) ===')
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
    salvar_usuario(nome, senha1.encode('utf-8'))
    print(f'Usuário "{nome}" cadastrado com sucesso.')


def verificar_senha_stored(senha: str, stored: str) -> bool:
    try:
        salt_b64, chave_b64 = stored.split('$')
        salt = base64.b64decode(salt_b64)
        chave_armazenada = base64.b64decode(chave_b64)
        chave_tentativa = hashlib.scrypt(senha.encode('utf-8'), salt=salt, n=SCRYPT_N, r=SCRYPT_R, p=SCRYPT_P)
        return secrets.compare_digest(chave_tentativa, chave_armazenada)
    except Exception:
        return False


def fazer_login():
    print('\n=== Login (scrypt) ===')
    nome = input('Usuário: ').strip()
    senha = getpass.getpass('Senha: ')
    usuarios = carregar_usuarios()
    if nome not in usuarios:
        print('Usuário não encontrado.')
        return False
    stored, data_hora = usuarios[nome]
    if verificar_senha_stored(senha, stored):
        print('Login bem-sucedido!')
        print(f'Usuário registrado em: {data_hora}')
        return True
    else:
        print('Senha incorreta.')
        return False


def principal():
    print('Bem-vindo ao Sistema (scrypt)!')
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
