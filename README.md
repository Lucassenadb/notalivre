# NotaLivre

Ferramenta de código aberto (CLI + biblioteca Python sem dependências externas) para converter notas fiscais eletrônicas (NF-e) em XML para planilhas CSV padronizadas, rodando 100% localmente no seu computador.

> **Status:** v0.1.0 (versão inicial).

## Por que existe?

Muitos pequenos negócios, freelancers e contadores precisam organizar arquivos `.xml` de notas fiscais em planilhas para conferência financeira, sem enviar documentos fiscais para serviços online de terceiros.

## Como usar

Requer **Python 3.10+**.

```bash
# Converter uma pasta com arquivos XML para CSV
python -m notalivre.cli ./notas --saida resumo.csv

# Converter um único arquivo XML
python -m notalivre.cli ./notas/exemplo.xml --saida resumo.csv
```

O CSV gerado usa codificação `UTF-8 com BOM` e separador `;`, abrindo corretamente direto no Excel em português.

### Colunas geradas

- `arquivo`
- `chave_acesso`
- `numero`
- `serie`
- `data_emissao`
- `emitente_cnpj`
- `emitente_nome`
- `destinatario_doc`
- `destinatario_nome`
- `valor_total`
- `qtd_itens`

## Testes

```bash
python -m unittest discover -s tests
```

## Próximos passos

- Suporte a NFS-e (padrões municipais e padrão nacional)
- Exportação de itens detalhados por nota
- Empacotamento para instalação via `pip`

## Licença

MIT
