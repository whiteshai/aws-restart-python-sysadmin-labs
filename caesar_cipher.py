#!/usr/bin/env python3
"""caesar_cipher.py - Implementação modular da Cifra de César (Lab de Funções e Depuração AWS re/Start)."""

import argparse
import string


ALPHABET = string.ascii_uppercase


def shift_text(message: str, shift: int) -> str:
    """Aplica o deslocamento da Cifra de César preservando maiúsculas/minúsculas e símbolos."""
    result: list[str] = []
    normalized_shift = shift % len(ALPHABET)

    for char in message:
        if char.upper() in ALPHABET:
            idx = ALPHABET.index(char.upper())
            shifted = ALPHABET[(idx + normalized_shift) % len(ALPHABET)]
            result.append(shifted if char.isupper() else shifted.lower())
        else:
            result.append(char)

    return "".join(result)


def encrypt(message: str, shift: int) -> str:
    return shift_text(message, shift)


def decrypt(message: str, shift: int) -> str:
    return shift_text(message, -shift)


def run_tests() -> None:
    sample = "AWS re/Start - DevOps 2026!"
    encrypted = encrypt(sample, 5)
    decrypted = decrypt(encrypted, 5)
    assert decrypted == sample, f"Esperado '{sample}', obtido '{decrypted}'"
    assert encrypt("XYZ", 3) == "ABC"
    assert decrypt("ABC", 3) == "XYZ"
    print("[OK] Todos os testes da Cifra de César passaram.")


def main() -> None:
    parser = argparse.ArgumentParser(description="Criptografia simples com Cifra de César.")
    parser.add_argument("--mode", choices=("encrypt", "decrypt"), default="encrypt")
    parser.add_argument("--shift", type=int, default=3)
    parser.add_argument("--message", default="")
    parser.add_argument("--test", action="store_true", help="Executa testes automatizados.")
    args = parser.parse_args()

    if args.test:
        run_tests()
        return

    if not args.message:
        parser.error("Informe --message ou use --test.")

    output = encrypt(args.message, args.shift) if args.mode == "encrypt" else decrypt(args.message, args.shift)
    print(output)


if __name__ == "__main__":
    main()
