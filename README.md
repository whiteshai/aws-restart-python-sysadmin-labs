# AWS re/Start — Python for Systems Administration Labs 🐍

Repositório com scripts em **Python 3** voltados à **administração de sistemas, automação e análise de logs**, baseados nos laboratórios concluídos no módulo de Programação Python do **AWS re/Start (Escola da Nuvem)**.

## Conceitos Aplicados
- Estruturas de dados, funções, módulos e manipulação de arquivos em Python 3
- Automação e administração de sistemas com biblioteca padrão (`os`, `platform`, `shutil`, `json`, `argparse`)
- Monitoramento e filtragem automatizada de logs de aplicação/infraestrutura
- Depuração, testes unitários simples e versionamento com Git

## Scripts Incluídos

| Script | Descrição |
| :--- | :--- |
| [`sysadmin_audit.py`](./sysadmin_audit.py) | Coleta diagnóstico do host (SO, arquitetura, CPUs, disco) e exporta relatório estruturado em JSON |
| [`log_monitor.py`](./log_monitor.py) | Analisa arquivos de log, contabiliza níveis (`ERROR`, `WARNING`, `INFO`) e alerta se ultrapassar um limite |
| [`caesar_cipher.py`](./caesar_cipher.py) | Implementação modular da Cifra de César (lab de funções e depuração do AWS re/Start) com testes integrados |

## Como Executar

Todos os scripts usam apenas a biblioteca padrão do Python 3 (sem dependências externas):

```bash
# 1. Auditoria rápida do ambiente em JSON
python3 sysadmin_audit.py --output host_report.json

# 2. Monitoramento de log com limite de erros
python3 log_monitor.py --file app.log --max-errors 5

# 3. Lab de funções e testes (Cifra de César)
python3 caesar_cipher.py --test
python3 caesar_cipher.py --mode encrypt --shift 3 --message "AWS Cloud Ops"
```

---
*Projeto de portfólio prático — Rodrigo Moreira ([LinkedIn](https://linkedin.com/in/rodrigomdsjr))*
