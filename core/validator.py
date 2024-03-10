#!/usr/bin/env python3
"""
Core validator — le o .env, cruza com schema, gera resultado.

Author: Guilherme Crepaldi
"""

import os
from core.schema import SchemaParser


class EnvValidator:
    """Validador principal. Recebe schema, valida .env files."""

    def __init__(self, schema_path, strict_mode=False):
        self.schema = SchemaParser(schema_path)
        self.strict_mode = strict_mode
        # TODO: permitir schema inline via dict futuramente
        # TODO: caching de schemas parseados

    def validate(self, env_path):
        """
        Valida um arquivo .env contra o schema.
        Retorna dict com resultados estruturados.
        """
        if not os.path.exists(env_path):
            return {
                "status": "error",
                "arquivo": env_path,
                "erros": [f"Arquivo nao encontrado: {env_path}"],
                "avisos": [],
                "variaveis_validas": [],
                "variaveis_invalidas": [],
                "ausentes": [],
            }

        env_vars = self._parse_env(env_path)
        resultado = {
            "status": "ok",
            "arquivo": env_path,
            "erros": [],
            "avisos": [],
            "variaveis_validas": [],
            "variaveis_invalidas": [],
            "ausentes": [],
            "total_validado": 0,
        }

        # Verifica obrigatorias
        for var_name, definicao in self.schema.get_required_vars().items():
            if var_name not in env_vars:
                resultado["ausentes"].append(var_name)
                resultado["erros"].append(f"Variavel obrigatoria ausente: {var_name}")
            else:
                valido, erro = self.schema.validate_value(var_name, env_vars[var_name])
                if valido:
                    resultado["variaveis_validas"].append(var_name)
                else:
                    resultado["variaveis_invalidas"].append({"var": var_name, "erro": erro})
                    resultado["erros"].append(f"{var_name}: {erro}")

        # Verifica opcionais
        for var_name, definicao in self.schema.get_optional_vars().items():
            if var_name in env_vars:
                valido, erro = self.schema.validate_value(var_name, env_vars[var_name])
                if valido:
                    resultado["variaveis_validas"].append(var_name)
                else:
                    resultado["variaveis_invalidas"].append({"var": var_name, "erro": erro})
                    resultado["avisos"].append(f"{var_name}: {erro}")

        # Strict mode: variaveis no .env que nao estao no schema
        if self.strict_mode:
            for var_name in env_vars:
                if var_name not in self.schema.variaveis:
                    resultado["erros"].append(
                        f"Variavel nao prevista no schema (strict): {var_name}"
                    )

        resultado["total_validado"] = len(resultado["variaveis_validas"]) + len(
            resultado["variaveis_invalidas"]
        )
        resultado["status"] = "error" if resultado["erros"] else "ok"

        # print(f"DEBUG: validacao concluida para {env_path}")  # DEBUG
        return resultado

    def _parse_env(self, env_path):
        """
        Parse simples de arquivo .env.
        Ignora comentarios e linhas vazias.
        Suporta valores com aspas simples e duplas.
        """
        variaveis = {}
        with open(env_path, "r", encoding="utf-8") as f:
            for linha in f:
                linha = linha.strip()
                if not linha or linha.startswith("#"):
                    continue

                if "=" not in linha:
                    # print(f"DEBUG: linha ignorada (sem =): {linha}")
                    continue

                chave, _, valor = linha.partition("=")
                chave = chave.strip()
                valor = valor.strip()

                # Remove aspas se houver
                if len(valor) >= 2 and (
                    (valor.startswith('"') and valor.endswith('"'))
                    or (valor.startswith("'") and valor.endswith("'"))
                ):
                    valor = valor[1:-1]

                # Ignora chave vazia
                if chave:
                    variaveis[chave] = valor

        return variaveis
