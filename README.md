# Affine Cipher

Projeto simples em Python para validar entradas de um programa de criptografia/decriptografia usando cifra afim.

No estado atual, o script recebe um arquivo `.txt`, uma senha/chave e uma operação, valida esses dados e informa qual será o arquivo de saída esperado.

## Requisitos

- Python 3 instalado
- Um arquivo de entrada no formato `.txt`

## Como executar

Use o script `affine_cipher.py` passando três argumentos:

```powershell
python .\affine_cipher.py ".\examples\arquivo de teste.txt" "1234" "criptografar"
```

Formato geral:

```powershell
python .\affine_cipher.py "<arquivo>" "<senha>" "<operação>"
```

## Operações disponíveis

- `criptografar`: valida um arquivo `.txt` comum e gera o nome esperado do arquivo cifrado.
- `decriptografar`: valida um arquivo cifrado. O nome do arquivo deve terminar com `_cifrado.txt`.

## Exemplos

Criptografar:

```powershell
python .\affine_cipher.py ".\examples\arquivo de teste.txt" "1234" "criptografar"
```

Saída esperada:

```text
Entradas válidas.
Arquivo de entrada: examples\arquivo de teste.txt
Operação: criptografar
Arquivo de saída: examples\arquivo de teste_cifrado.txt
```

Decriptografar:

```powershell
python .\affine_cipher.py ".\examples\arquivo de teste_cifrado.txt" "1234" "decriptografar"
```

Saída esperada:

```text
Entradas válidas.
Arquivo de entrada: examples\arquivo de teste_cifrado.txt
Operação: decriptografar
Arquivo de saída: examples\arquivo de teste_decifrado.txt
```

## Validações realizadas

O programa verifica se:

- A quantidade de argumentos está correta.
- O arquivo informado existe.
- A operação é `criptografar` ou `decriptografar`.
- A senha/chave não está vazia.
- O arquivo possui extensão `.txt`.
- Para decriptografar, o arquivo termina com `_cifrado.txt`.

## Estrutura do projeto

```text
affine-cipher/
|-- affine_cipher.py
|-- examples/
|   `-- arquivo de teste.txt
|-- .gitignore
`-- README.md
```

## Observação

Para executar o projeto, chame sempre o arquivo Python `affine_cipher.py`.
O arquivo `.txt` deve ser passado como argumento, não executado diretamente pelo Python.
