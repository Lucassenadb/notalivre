"""Testes unitários do parser do NotaLivre."""

import unittest

from notalivre.parser import parse_nfe_xml

SAMPLE_NFE = """<?xml version="1.0" encoding="UTF-8"?>
<nfeProc xmlns="http://www.portalfiscal.inf.br/nfe" versao="4.00">
  <NFe>
    <infNFe Id="NFe35260112345678000195550010000001231000001234" versao="4.00">
      <ide>
        <serie>1</serie>
        <nNF>123</nNF>
        <dhEmi>2026-01-15T10:30:00-03:00</dhEmi>
      </ide>
      <emit>
        <CNPJ>12345678000195</CNPJ>
        <xNome>Empresa Exemplo Ltda</xNome>
      </emit>
      <dest>
        <CPF>12345678900</CPF>
        <xNome>Cliente Teste</xNome>
      </dest>
      <det nItem="1"><prod><xProd>Produto A</xProd></prod></det>
      <det nItem="2"><prod><xProd>Produto B</xProd></prod></det>
      <total>
        <ICMSTot>
          <vNF>249.90</vNF>
        </ICMSTot>
      </total>
    </infNFe>
  </NFe>
</nfeProc>
"""


class TestParser(unittest.TestCase):
    def test_parse_nfe_valida(self) -> None:
        nota = parse_nfe_xml(SAMPLE_NFE, arquivo="nota_123.xml")
        self.assertEqual(nota.arquivo, "nota_123.xml")
        self.assertEqual(nota.chave_acesso, "35260112345678000195550010000001231000001234")
        self.assertEqual(nota.numero, "123")
        self.assertEqual(nota.serie, "1")
        self.assertEqual(nota.emitente_cnpj, "12345678000195")
        self.assertEqual(nota.destinatario_doc, "12345678900")
        self.assertEqual(nota.valor_total, "249.90")
        self.assertEqual(nota.qtd_itens, 2)

    def test_parse_xml_sem_inf_nfe(self) -> None:
        with self.assertRaises(ValueError):
            parse_nfe_xml("<root><item/></root>")


if __name__ == "__main__":
    unittest.main()
