#!/usr/bin/env python3
"""Testes basicos do validador."""

import sys
import os
import tempfile

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from core.schema import SchemaParser
from core.validator import EnvValidator


def test_parse_env_simples():
    """Testa parser de .env com variaveis basicas."""
    with tempfile.NamedTemporaryFile(mode="w", suffix=".env", delete=False) as f:
        f.write("DB_HOST=localhost\nDB_PORT=5432\n# comentario\n\nAPP_DEBUG=true\n")
        f.flush()
        fname = f.name

    try:
        # Usamos schema padrao do samples
        validator = EnvValidator(
            schema_path=os.path.join(os.path.dirname(__file__), "..", "samples", "schema.yaml")
        )
        variaveis = validator._parse_env(fname)
        assert variaveis["DB_HOST"] == "localhost"
        assert variaveis["DB_PORT"] == "5432"
        assert variaveis["APP_DEBUG"] == "true"
        assert "comentario" not in variaveis
    finally:
        os.unlink(fname)


def test_parse_env_com_aspas():
    """Valores com aspas devem ser limpos."""
    with tempfile.NamedTemporaryFile(mode="w", suffix=".env", delete=False) as f:
        f.write('DB_NAME="meu_banco"\nAPP_URL=\'http://teste.com\'\n')
        f.flush()
        fname = f.name

    try:
        validator = EnvValidator(
            schema_path=os.path.join(os.path.dirname(__file__), "..", "samples", "schema.yaml")
        )
        variaveis = validator._parse_env(fname)
        assert variaveis["DB_NAME"] == "meu_banco"
        assert variaveis["APP_URL"] == "http://teste.com"
    finally:
        os.unlink(fname)


def test_schema_parser():
    """Schema YAML deve carregar e identificar obrigatorias."""
    schema_path = os.path.join(os.path.dirname(__file__), "..", "samples", "schema.yaml")
    parser = SchemaParser(schema_path)
    assert len(parser.variaveis) > 0
    assert "DB_HOST" in parser.variaveis
    assert "APP_URL" in parser.variaveis

    required = parser.get_required_vars()
    assert "DB_HOST" in required
    assert "DB_PASS" in required


# TODO: testar validacao de tipos (int, bool, url)
# TODO: testar strict mode
# TODO: testar HTML reporter

if __name__ == "__main__":
    test_parse_env_simples()
    test_parse_env_com_aspas()
    test_schema_parser()
    print("Todos os testes passaram!")
