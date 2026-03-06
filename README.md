# Gerador de Senhas

Um gerador simples de senhas desenvolvido em Python.
O programa cria uma senha aleatória utilizando letras, números e caracteres especiais para formar combinações mais seguras.

## Descrição

Este projeto foi desenvolvido com o objetivo de praticar conceitos básicos de programação em Python, como manipulação de strings, uso de bibliotecas e geração de dados aleatórios.

O script gera uma senha com 10 caracteres aleatórios combinando letras maiúsculas, letras minúsculas, dígitos e símbolos.

## Tecnologias utilizadas

* Python
* Biblioteca `string` (biblioteca padrão do Python)
* Biblioteca `numpy`

## Como funciona

O programa utiliza o módulo `string` para obter conjuntos de caracteres (letras, números e símbolos) e os combina em uma única sequência.

Em seguida, a função `numpy.random.choice()` seleciona caracteres aleatórios dessa sequência para formar a senha.

## Exemplo de saída

```
========================================
GERADOR DE SENHAS
========================================

Sua senha segura é:

# A9$fK!2pQ@

========================================
```

## Estrutura do projeto

```
password-manager
│
├── password_manager1.py
└── README.md
```

## Possíveis melhorias

* Permitir que o usuário escolha o tamanho da senha
* Permitir selecionar quais tipos de caracteres utilizar
* Implementar verificação de força da senha
* Criar uma interface gráfica para o programa

## Autora

Roberta
Estudante de Ciência da Computação
