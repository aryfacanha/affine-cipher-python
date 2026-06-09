import hashlib
import hmac
import os
import sys
from pathlib import Path

VALID_OPERATIONS = {"criptografar", "decriptografar"}
ALPHABET_SIZE = 26
VALID_A_VALUES = [3, 5, 7, 9, 11, 15, 17, 19, 21, 23, 25]
HEADER_PREFIX = "AFFINE_CIPHER_V1:"
HMAC_PREFIX = "HMAC_SHA256:"
PBKDF2_ITERATIONS = 100_000
SALT_SIZE = 16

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

def encrypt_char(char, a, b):
    if "A" <= char <= "Z":
        x = ord(char) - ord("A")
        encrypted = (a * x + b) % ALPHABET_SIZE
        return chr(encrypted + ord("A"))
    
    if "a" <= char <= "z":
        x = ord(char) - ord("a")
        encrypted = (a * x + b) % ALPHABET_SIZE
        return chr(encrypted + ord("a"))
    
    return char

def decrypt_char(char, a, b):
    inverse_a = pow(a, -1, ALPHABET_SIZE)

    if "A" <= char <= "Z":
        y = ord(char) - ord("A")
        decrypted = (inverse_a * (y - b)) % ALPHABET_SIZE
        return chr(decrypted + ord("A"))
    
    if "a" <= char <= "z":
        y = ord(char) - ord("a")
        decrypted = (inverse_a * (y - b)) % ALPHABET_SIZE
        return chr(decrypted + ord("a"))
    
    return char

def encrypt_text(text, a, b):
    return "".join(encrypt_char(char, a, b) for char in text)

def decrypt_text(text, a, b):
    return "".join(decrypt_char(char, a, b) for char in text)

def generate_salt():
    return os.urandom(SALT_SIZE)

def derive_affine_parameters(password, salt):
    derived_key = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        PBKDF2_ITERATIONS,
        dklen=64,
    )
    a = VALID_A_VALUES[derived_key[0] % len(VALID_A_VALUES)]
    b = derived_key[1] % ALPHABET_SIZE
    auth_key = derived_key[32:64]
    return a, b, auth_key

def generate_hmac(auth_key, content):
    return hmac.new(
        auth_key,
        content.encode("utf-8"),
        hashlib.sha256,
    ).hexdigest()

def encrypt_file(file_path, password, output_path):
    content = file_path.read_text(encoding="utf-8")
    salt = generate_salt()
    a, b, auth_key = derive_affine_parameters(password, salt)
    encrypted_content = encrypt_text(content, a, b)
    content_hmac = generate_hmac(auth_key, encrypted_content)

    output = f"{HEADER_PREFIX}{salt.hex()}\n{HMAC_PREFIX}{content_hmac}\n{encrypted_content}"
    output_path.write_text(output, encoding="utf-8")

def decrypt_file(file_path, password, output_path):
    content = file_path.read_text(encoding="utf-8")
    parts = content.split("\n", 2)

    if len(parts) != 3:
        raise ValueError("Arquivo cifrado inválido ou sem cabeçalho esperado.")
    
    header, hmac_header, encrypted_content = parts

    if not header.startswith(HEADER_PREFIX):
        raise ValueError("Arquivo cifrado inválido ou sem cabeçalho esperado.")
    
    if not hmac_header.startswith(HMAC_PREFIX):
        raise ValueError("Arquivo cifrado inválido ou sem HMAC esperado.")
    
    salt_hex = header.removeprefix(HEADER_PREFIX)
    expected_hmac = hmac_header.removeprefix(HMAC_PREFIX)

    try:
        salt = bytes.fromhex(salt_hex)
    except ValueError as error:
        raise ValueError("Salt inválido no cabeçalho do arquivo cifrado.") from error
    
    if len(salt) != SALT_SIZE:
        raise ValueError("Salt inválido no cabeçalho do arquivo cifrado.")
    
    a, b, auth_key = derive_affine_parameters(password, salt)
    calculated_hmac = generate_hmac(auth_key, encrypted_content)

    if not hmac.compare_digest(expected_hmac, calculated_hmac):
        raise ValueError("Senha incorreta ou arquivo cifrado adulterado.")
    
    decrypted_content = decrypt_text(encrypted_content, a, b)
    output_path.write_text(decrypted_content, encoding="utf-8")

def main():
    try:
        file_path, password, operation = validade_arguments(sys.argv[1:])
        output_path = build_output_path(file_path, operation)

        if operation == "criptografar":
            encrypt_file(file_path, password, output_path)
            print(f"Arquivo criptografado com sucesso: {output_path}")
        else:
            decrypt_file(file_path, password, output_path)
            print(f"Arquivo decriptografado com sucesso: {output_path}")

    except ValueError as error:
        print(f"Erro: {error}")
        sys.exit(1)

if __name__ == "__main__":
    main()
