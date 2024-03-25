Anotações pessoais — env-validator
====================================

Ideias que ficaram de fora:
- Suporte a schema inline (via string, sem YAML)
- Plugin system para tipos custom
- Dockerfile pra rodar como container
- Integração com CI (GitHub Actions output)

Problemas conhecidos:
- O parser de .env eh simple demais — nao lida com export, multi-line, ou interpolacao ${VAR}
- Reporter HTML nao tem CSS externo ainda
- Preciso testar com .env de producao real

Roadmap pessoal:
1. Adicionar --init pra gerar schema template
2. Suporte a .env.encrypted (vault?)
3. Modo watch que fica monitorando alteracoes

Comentários:
- 2024-03-10: comecei com schema parser, depois validator. O reporter veio por ultimo.
- 2024-03-20: precisei refatorar o SchemaParser pra aceitar default values. Agora ta mais limpo.
