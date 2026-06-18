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

## Referência bibliográfica

A implementação da cifra afim foi baseada na descrição de cifras clássicas por substituição e aritmética modular apresentada em:

STALLINGS, William. *Cryptography and Network Security: Principles and Practice*. 7. ed. Boston: Pearson, 2017.

Também foi consultada a documentação oficial do Python para as bibliotecas padrão utilizadas no apoio à integridade e derivação de chave:

- PYTHON SOFTWARE FOUNDATION. *hashlib - Secure hashes and message digests*. Disponível em: https://docs.python.org/3/library/hashlib.html.
- PYTHON SOFTWARE FOUNDATION. *hmac - Keyed-Hashing for Message Authentication*. Disponível em: https://docs.python.org/3/library/hmac.html.

## Uso de IA generativa

Conforme a Instrução Normativa nº 16/2026 do IFRS, informa-se que houve uso de IA generativa como ferramenta de apoio no desenvolvimento deste trabalho.

- IA utilizada: ChatGPT/Codex, da OpenAI.
- Proporção estimada do trabalho com apoio de IA generativa: aproximadamente 30%.
- Forma de uso: apoio na implementação e revisão do código Python, validação de ideias, organização da documentação e melhoria da clareza textual do README.
- Responsabilidade: a IA generativa não foi utilizada como referência bibliográfica. As decisões finais, a revisão crítica, os testes e a responsabilidade pelo conteúdo permanecem com os autores do trabalho.
- Referência normativa: INSTITUTO FEDERAL DE EDUCAÇÃO, CIÊNCIA E TECNOLOGIA DO RIO GRANDE DO SUL. *Instrução Normativa nº 16/2026 - GAB-REI*, 26 maio 2026. Disponível em: https://ifrs.edu.br/wp-content/uploads/2026/05/Instrucao-Normativa-n%C2%B0-16-2026.pdf.
