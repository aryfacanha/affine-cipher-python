import sys
from pathlib import Path

VALID_OPERATIONS = {"criptografar", "decriptografar"}

def validade_arguments(args):
    if len(args) != 3:
        raise ValueError("Número inválido de argumentos.")
    
    file_path = Path(args[0])
    password = args[1]
    operation = args[2]

    if not file_path.exists():
        raise ValueError(f"Arquivo não encontrado: {file_path}")
    
    if operation not in VALID_OPERATIONS:
        raise ValueError("Operação inválida. Use 'criptografar' ou 'decriptografar'.")
    
    if password == "":
        raise ValueError("A chave/senha não pode ser vazia.")
    
    if file_path.suffix != ".txt":
        raise ValueError("O arquivo deve estar em formato '.txt'.")
    
    if operation == "decriptografar" and not file_path.name.endswith("_cifrado.txt"):
        raise ValueError("Para decriptografar, o arquivo deve terminar com '_cifrado.txt'")
    
    return file_path, password, operation

def build_output_path(file_path, operation):
    if operation == "criptografar":
        output_name = file_path.stem + "_cifrado" + file_path.suffix
        return file_path.with_name(output_name)
    
    if operation == "decriptografar":
        output_name = file_path.name.replace("_cifrado.txt", "_decifrado.txt")
        return file_path.with_name(output_name)
    
    raise ValueError("Operação inválida.")

def main():
    try:
        file_path, password, operation = validade_arguments(sys.argv[1:])
        output_path = build_output_path(file_path, operation)

        print("Entradas válidas.")
        print(f"Arquivo de entrada: {file_path}")
        print(f"Operação: {operation}")
        print(f"Arquivo de saída: {output_path}")

    except ValueError as error:
        print(f"Erro {error}")
        sys.exit(1)

if __name__ == "__main__":
    main()