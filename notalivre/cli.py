"""Interface de linha de comando do NotaLivre."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path
import sys

from .parser import parse_nfe_file

FIELDNAMES = [
    "arquivo",
    "chave_acesso",
    "numero",
    "serie",
    "data_emissao",
    "emitente_cnpj",
    "emitente_nome",
    "destinatario_doc",
    "destinatario_nome",
    "valor_total",
    "qtd_itens",
]


def collect_xml_files(target: Path) -> list[Path]:
    if target.is_file():
        return [target]
    if target.is_dir():
        return sorted(p for p in target.rglob("*.xml") if p.is_file())
    raise FileNotFoundError(f"Caminho não encontrado: {target}")


def convert_to_csv(target: Path, output: Path, delimiter: str = ";") -> tuple[int, list[str]]:
    files = collect_xml_files(target)
    rows: list[dict[str, str | int]] = []
    errors: list[str] = []

    for xml_path in files:
        try:
            rows.append(parse_nfe_file(xml_path).to_row())
        except Exception as exc:
            errors.append(f"{xml_path.name}: {exc}")

    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", encoding="utf-8-sig", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=FIELDNAMES, delimiter=delimiter)
        writer.writeheader()
        writer.writerows(rows)

    return len(rows), errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="notalivre",
        description="Converte arquivos XML de NF-e em uma planilha CSV local.",
    )
    parser.add_argument("entrada", type=Path, help="Arquivo .xml ou pasta com arquivos .xml")
    parser.add_argument(
        "--saida",
        type=Path,
        default=Path("notas.csv"),
        help="Caminho do CSV de saída (padrão: notas.csv)",
    )
    parser.add_argument(
        "--separador",
        default=";",
        help="Separador de colunas no CSV (padrão: ';')",
    )
    args = parser.parse_args(argv)

    count, errors = convert_to_csv(args.entrada, args.saida, delimiter=args.separador)
    print(f"Convertidas {count} nota(s) para {args.saida}")
    for err in errors:
        print(f"Aviso: {err}", file=sys.stderr)
    return 0 if count > 0 or not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
