# env-validator

Validate `.env` files against a YAML schema definition. CLI tool for enforcing environment variable types, presence, and format.

## Why

Environment variables are the Achilles' heel of configuration. A missing `DATABASE_URL` or a `PORT=abc` can take down a service silently. `env-validator` catches these issues before they reach production — by validating your `.env` against a typed schema.

## Quick start

```bash
pip install -r requirements.txt

# Validate using the sample schema
python main.py

# Custom schema and env file, JSON output
python main.py --schema my-schema.yaml --env .env.production --output json

# Strict mode — flag extra variables as errors
python main.py --strict
```

## Schema format

Define variables in YAML with type, required flag, regex pattern, and description:

```yaml
variables:
  DB_HOST:
    type: str
    required: true
    description: "Database hostname"

  DB_PORT:
    type: port
    required: false
    default: 5432

  APP_ENV:
    type: str
    pattern: "^(development|staging|production)$"
```

### Supported types

`str`, `int`, `float`, `bool`, `url`, `email`, `port`, `path`

## CLI reference

| Flag | Description |
|------|-------------|
| `--schema, -s` | Path to schema YAML |
| `--env, -e` | Path to .env file |
| `--strict` | Flag extra variables as errors |
| `--output, -o` | Output format: `table` (default), `json`, `html` |
| `--output-file, -f` | Save report to file |

## Output formats

- **table**: human-readable terminal output
- **json**: structured data for CI/automation
- **html**: styled report with error highlighting

## Example

```bash
python main.py --schema samples/schema.yaml --env samples/.env.example --output table
```

```
============================================================
  env-validator :: samples/.env.example
  Status: ERROR
  Total validado: 16
============================================================

  ✓ Variaveis validas:
    - DB_HOST
    - DB_PORT
    ...

  ✗ Erros (1):
    - SMTP_PASS: Variavel obrigatoria ausente: SMTP_PASS
```

## License

MIT — Guilherme Crepaldi
