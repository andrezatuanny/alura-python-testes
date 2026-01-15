import pytest
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from models.user_model import serialize_user

def test_serialize_user_completo():
    user ={
        "email": "teste@mail.com",
        "name": "Teste Esse",
        "address": "Rua do teste. 123",
        "role": "admin"
    }
    resultado = serialize_user(user)

    esperado = {
        "email": "teste@mail.com",
        "name": "Teste Esse",
        "address": "Rua do teste. 123",
        "role": "admin"
    }
    assert resultado == esperado

def test_serialize_user_incompleto():
    user ={
        "email": "teste@mail.com"
    }
    resultado = serialize_user(user)

    esperado = {
        "email": "teste@mail.com",
        "name": "",
        "address": "",
        "role": "cliente"
    }
    assert resultado == esperado

def test_serialize_user_vazio():
    user ={}
    resultado = serialize_user(user)

    esperado = {
        "email": None,
        "name": "",
        "address": "",
        "role": "cliente"
    }
    assert resultado == esperado

def test_serialize_user_esperado():
    user ={"email": 234565,
        "name": "Esse nome, com virgula",
        "address": {"rua": "123 exemplo"},
        "role": True
    }
    resultado = serialize_user(user)

    esperado = {
        "email": 234565,
        "name": "Esse nome, com virgula",
        "address": {"rua": "123 exemplo"},
        "role": True
    }
    assert resultado == esperado

def test_serialize_user_inteiro():
    with pytest.raises(AttributeError):
        serialize_user(12345)

def test_serialize_user_string():
    with pytest.raises(AttributeError):
        serialize_user("teste com string")

def test_serialize_user_lista():
    with pytest.raises(AttributeError):
        serialize_user([])

def test_serialize_user_none():
    with pytest.raises(AttributeError):
        serialize_user(None)

def test_serialize_user_dic_nome():
    user = {"email": None,
                "name": None,
                "address": None,
                "role": None
                }
    resultado = serialize_user(user)

    esperado = {
            "email": None,
            "name": None,
            "address": None,
            "role": None
    }
    assert resultado == esperado