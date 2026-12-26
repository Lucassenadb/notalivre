"""Parser de arquivos XML de NF-e usando apenas a biblioteca padrão."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from pathlib import Path
import xml.etree.ElementTree as ET


def _strip_ns(tag: str) -> str:
    if "}" in tag:
        return tag.split("}", 1)[1]
    return tag


def _find_child(elem: ET.Element | None, name: str) -> ET.Element | None:
    if elem is None:
        return None
    for child in elem:
        if _strip_ns(child.tag) == name:
            return child
    return None


def _find_descendant(elem: ET.Element | None, name: str) -> ET.Element | None:
    if elem is None:
        return None
    for node in elem.iter():
        if _strip_ns(node.tag) == name:
            return node
    return None


def _child_text(elem: ET.Element | None, name: str) -> str:
    child = _find_child(elem, name)
    if child is None or child.text is None:
        return ""
    return child.text.strip()


@dataclass(frozen=True)
class NotaFiscal:
    arquivo: str
    chave_acesso: str
    numero: str
    serie: str
    data_emissao: str
    emitente_cnpj: str
    emitente_nome: str
    destinatario_doc: str
    destinatario_nome: str
    valor_total: str
    qtd_itens: int

    def to_row(self) -> dict[str, str | int]:
        return asdict(self)


def parse_nfe_xml(xml_content: str | bytes, arquivo: str = "") -> NotaFiscal:
    """Extrai campos principais de uma NF-e em XML."""
    root = ET.fromstring(xml_content)
    inf_nfe = _find_descendant(root, "infNFe")
    if inf_nfe is None:
        raise ValueError("Elemento <infNFe> não encontrado no XML informado.")

    chave = inf_nfe.attrib.get("Id", "")
    if chave.startswith("NFe"):
        chave = chave[3:]

    ide = _find_child(inf_nfe, "ide")
    emit = _find_child(inf_nfe, "emit")
    dest = _find_child(inf_nfe, "dest")
    total = _find_child(inf_nfe, "total")
    icms_tot = _find_child(total, "ICMSTot")
    itens = [c for c in inf_nfe if _strip_ns(c.tag) == "det"]

    dest_doc = _child_text(dest, "CNPJ") or _child_text(dest, "CPF")
    data_emissao = _child_text(ide, "dhEmi") or _child_text(ide, "dEmi")

    return NotaFiscal(
        arquivo=arquivo,
        chave_acesso=chave,
        numero=_child_text(ide, "nNF"),
        serie=_child_text(ide, "serie"),
        data_emissao=data_emissao,
        emitente_cnpj=_child_text(emit, "CNPJ") or _child_text(emit, "CPF"),
        emitente_nome=_child_text(emit, "xNome"),
        destinatario_doc=dest_doc,
        destinatario_nome=_child_text(dest, "xNome"),
        valor_total=_child_text(icms_tot, "vNF"),
        qtd_itens=len(itens),
    )


def parse_nfe_file(path: str | Path) -> NotaFiscal:
    """Lê um arquivo XML do disco e extrai os dados da NF-e."""
    file_path = Path(path)
    return parse_nfe_xml(file_path.read_bytes(), arquivo=file_path.name)
