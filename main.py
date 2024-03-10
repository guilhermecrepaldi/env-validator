#!/usr/bin/env python3
"""
env-validator: validador de arquivos .env com schema YAML.
CLI entry point — usa argparse pra tudo.

Author: Guilherme Crepaldi
"""

import argparse
import sys
import os

# Adiciona o diretório raiz ao path caso rode como script
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from core.validator import EnvValidator
from core.reporter import Reporter
from config import DEFAULTS


def parse_args(argv=None):
    parser = argparse.ArgumentParser(
        description="env-validator — valida arquivos .env contra schema YAML"
    )

    parser.add_argument(
        "--schema",
        "-s",
        default=DEFAULTS["schema_path"],
        help="Caminho para o schema YAML (default: samples/schema.yaml)",
    )
    parser.add_argument(
        "--env",
        "-e",
        default=DEFAULTS["env_path"],
        help="Caminho para o arquivo .env (default: samples/.env.example)",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Modo estrito — variaveis extras no .env disparam warning como erro",
    )
    parser.add_argument(
        "--output",
        "-o",
        choices=["table", "json", "html"],
        default=DEFAULTS["output_format"],
        help="Formato de saída (default: table)",
    )
    parser.add_argument(
        "--output-file",
        "-f",
        default=None,
        help="Salva o report em arquivo (opcional)",
    )

    return parser.parse_args(argv)


def main():
    args = parse_args()
    validator = EnvValidator(schema_path=args.schema, strict_mode=args.strict)
    resultado = validator.validate(args.env)

    reporter = Reporter(resultado, output_format=args.output)

    if args.output_file:
        reporter.save(args.output_file)
        # print(f"Relatório salvo em: {args.output_file}")  # DEBUG: descomentar se quiser
    else:
        print(reporter.render())


if __name__ == "__main__":
    main()
