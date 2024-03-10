#!/usr/bin/env python3
"""
Reporter — formata saida da validacao em table, json ou HTML.

Author: Guilherme Crepaldi
"""

import json


class Reporter:
    """Transforma resultado da validacao em output legivel."""

    def __init__(self, resultado, output_format="table"):
        self.resultado = resultado
        self.output_format = output_format
        self._html_template = None  # TODO: carregar template externo

    def render(self):
        if self.output_format == "json":
            return self._render_json()
        elif self.output_format == "html":
            return self._render_html()
        else:
            return self._render_table()

    def save(self, filepath):
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(self.render())

    def _render_json(self):
        return json.dumps(self.resultado, indent=2, ensure_ascii=False)

    def _render_table(self):
        linhas = []
        linhas.append("=" * 60)
        linhas.append(f"  env-validator :: {self.resultado['arquivo']}")
        linhas.append(f"  Status: {self.resultado['status'].upper()}")
        linhas.append(f"  Total validado: {self.resultado['total_validado']}")
        linhas.append("=" * 60)

        if self.resultado["variaveis_validas"]:
            linhas.append("\n  ✓ Variaveis validas:")
            for v in self.resultado["variaveis_validas"]:
                linhas.append(f"    - {v}")

        # TODO: colorir erros em vermelho no terminal
        if self.resultado["erros"]:
            linhas.append(f"\n  ✗ Erros ({len(self.resultado['erros'])}):")
            for e in self.resultado["erros"]:
                linhas.append(f"    - {e}")

        if self.resultado["avisos"]:
            linhas.append(f"\n  ⚠ Avisos ({len(self.resultado['avisos'])}):")
            for a in self.resultado["avisos"]:
                linhas.append(f"    - {a}")

        if self.resultado["ausentes"]:
            linhas.append(f"\n  ! Ausentes ({len(self.resultado['ausentes'])}):")
            for a in self.resultado["ausentes"]:
                linhas.append(f"    - {a}")

        linhas.append("\n" + "=" * 60)
        return "\n".join(linhas)

    def _render_html(self):
        # HTML basico — melhorar com CSS se sobrar tempo
        status_class = "ok" if self.resultado["status"] == "ok" else "error"
        html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<title>env-validator Report</title>
<style>
  body {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif; max-width: 800px; margin: 40px auto; padding: 0 20px; background: #f8f9fa; }}
  h1 {{ color: #333; }}
  .status.ok {{ color: #28a745; font-weight: bold; }}
  .status.error {{ color: #dc3545; font-weight: bold; }}
  .var-list {{ list-style: none; padding: 0; }}
  .var-list li {{ padding: 4px 8px; margin: 2px 0; border-radius: 4px; }}
  .valid {{ background: #d4edda; }}
  .invalid {{ background: #f8d7da; }}
  .warning {{ background: #fff3cd; }}
  .summary {{ padding: 12px; background: white; border-radius: 8px; box-shadow: 0 1px 3px rgba(0,0,0,0.1); }}
</style>
</head>
<body>
  <h1>env-validator Report</h1>
  <div class="summary">
    <p>Arquivo: <code>{self.resultado['arquivo']}</code></p>
    <p>Status: <span class="status {status_class}">{self.resultado['status'].upper()}</span></p>
    <p>Total validado: {self.resultado['total_validado']}</p>
  </div>
"""
        if self.resultado["variaveis_validas"]:
            html += '<h3>✓ Variaveis validas</h3><ul class="var-list">'
            for v in self.resultado["variaveis_validas"]:
                html += f'<li class="valid">{v}</li>'
            html += "</ul>"

        if self.resultado["erros"]:
            html += '<h3>✗ Erros</h3><ul class="var-list">'
            for e in self.resultado["erros"]:
                html += f'<li class="invalid">{e}</li>'
            html += "</ul>"

        if self.resultado["avisos"]:
            html += '<h3>⚠ Avisos</h3><ul class="var-list">'
            for a in self.resultado["avisos"]:
                html += f'<li class="warning">{a}</li>'
            html += "</ul>"

        html += "</body></html>"
        return html
