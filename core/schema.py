#!/usr/bin/env python3
"""
Parser de schema YAML para validacao de .env files.

Author: Guilherme Crepaldi
"""

import yaml
import re
import os


class SchemaParser:
    """Le e valida o arquivo de schema YAML."""

    def __init__(self, schema_path):
        self.schema_path = schema_path
        self.raw = None
        self.variaveis = {}  # nome_da_var -> definicao

        if not os.path.exists(schema_path):
            raise FileNotFoundError(f"Schema nao encontrado: {schema_path}")

        self._load()

    def _load(self):
        with open(self.schema_path, "r", encoding="utf-8") as f:
            self.raw = yaml.safe_load(f)

        if not self.raw or "variables" not in self.raw:
            raise ValueError("Schema invalido: precisa de chave 'variables'")

        for var_name, definition in self.raw["variables"].items():
            if not isinstance(definition, dict):
                # Pula variaveis mal formatadas
                continue
            self.variaveis[var_name] = {
                "type": definition.get("type", "str"),
                "required": definition.get("required", False),
                "pattern": definition.get("pattern", None),
                "description": definition.get("description", ""),
                "default": definition.get("default", None),
            }

    def get_required_vars(self):
        return {k: v for k, v in self.variaveis.items() if v["required"]}

    def get_optional_vars(self):
        return {k: v for k, v in self.variaveis.items() if not v["required"]}

    def validate_value(self, var_name, value):
        """
        Valida um valor contra a definicao do schema.
        Retorna (is_valid, erro_msg).
        """
        if var_name not in self.variaveis:
            # Variavel nao definida no schema — passa batido (a menos que strict mode)
            return True, None

        definition = self.variaveis[var_name]
        tipo = definition["type"]
        pattern = definition["pattern"]

        # Valida tipo
        if tipo == "int":
            try:
                int(value)
            except (ValueError, TypeError):
                return False, f"Esperado int, recebido '{value}'"
        elif tipo == "float":
            try:
                float(value)
            except (ValueError, TypeError):
                return False, f"Esperado float, recebido '{value}'"
        elif tipo == "bool":
            if value.lower() not in ("true", "false", "1", "0", "yes", "no"):
                return False, f"Esperado bool, recebido '{value}'"
        elif tipo == "url":
            if not re.match(r"^https?://", value):
                return False, f"URL invalida: '{value}'"
        elif tipo == "email":
            if not re.match(r"^[^@]+@[^@]+\.[^@]+$", value):
                return False, f"Email invalido: '{value}'"
        elif tipo == "port":
            try:
                porta = int(value)
                if porta < 1 or porta > 65535:
                    return False, f"Porta fora do range: {value}"
            except ValueError:
                return False, f"Porta deve ser numero: '{value}'"
        elif tipo == "path":
            # So verifica se nao esta vazio
            if not value.strip():
                return False, "Caminho vazio"

        # Valida pattern regex se existir
        if pattern:
            if not re.match(pattern, str(value)):
                return False, f"Nao corresponde ao pattern '{pattern}': '{value}'"

        return True, None
