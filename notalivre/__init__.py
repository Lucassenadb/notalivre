"""NotaLivre: conversor local de NF-e XML para CSV."""

from .parser import NotaFiscal, parse_nfe_file, parse_nfe_xml

__all__ = ["NotaFiscal", "parse_nfe_file", "parse_nfe_xml"]
__version__ = "0.1.0"
