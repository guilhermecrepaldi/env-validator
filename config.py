#!/usr/bin/env python3
"""
Configuracoes e defaults do env-validator.

Author: Guilherme Crepaldi
"""

import os

ROOT_DIR = os.path.dirname(os.path.abspath(__file__))

DEFAULTS = {
    "schema_path": os.path.join(ROOT_DIR, "samples", "schema.yaml"),
    "env_path": os.path.join(ROOT_DIR, "samples", ".env.example"),
    "output_format": "table",
}

# Tipos suportados pelo validador — isso aqui pode crescer
TIPOS_VALIDOS = {"str", "int", "float", "bool", "url", "email", "port", "path"}
