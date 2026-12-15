import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "kit"))
import dimensoes  # noqa: E402


def respostas(n=11, passo="ligar para o RH às 9h"):
    r = [f"resposta {i}" for i in range(n)]
    if n:
        r[-1] = passo
    return r


class TesteDimensoes(unittest.TestCase):
    def test_tem_11_perguntas_de_0_a_10(self):
        d = dimensoes.carregar()
        self.assertEqual([p["n"] for p in d["perguntas"]], list(range(11)))

    def test_aviso_diz_que_nao_e_fisica(self):
        self.assertIn("Não é física", dimensoes.carregar()["aviso"])

    def test_montar_completo(self):
        md, branco = dimensoes.montar("mudar de emprego", respostas(), hoje="2026-12-15")
        self.assertEqual(branco, [])
        self.assertIn("## 0. Ponto", md)
        self.assertIn("## 10. De volta ao ponto", md)
        self.assertIn("Próximo passo (24 h): ligar para o RH às 9h", md)
        self.assertNotIn("Atenção:", md)

    def test_branco_e_listado(self):
        r = respostas()
        r[3] = "   "
        md, branco = dimensoes.montar("x", r, hoje="2026-12-15")
        self.assertEqual(branco, [3])
        self.assertIn("(em branco)", md)
        self.assertIn("1 pergunta(s) em branco: 3", md)

    def test_sem_proximo_passo_avisa(self):
        md, branco = dimensoes.montar("x", respostas(passo=""), hoje="2026-12-15")
        self.assertEqual(branco, [10])
        self.assertIn("volte à pergunta 10", md)

    def test_numero_errado_de_respostas(self):
        with self.assertRaises(ValueError):
            dimensoes.montar("x", respostas(5))

    def test_slug_com_acento_e_simbolos(self):
        self.assertEqual(dimensoes.slug("Mudar de emprego?"), "mudar-de-emprego")
        self.assertEqual(dimensoes.slug("Decisão: comprar o carro!"), "decisao-comprar-o-carro")
        self.assertEqual(dimensoes.slug("???"), "tema")

    def test_cli_sem_perguntar_grava_arquivo(self):
        with tempfile.TemporaryDirectory() as t:
            rj = Path(t) / "r.json"
            rj.write_text(json.dumps(respostas()), encoding="utf-8")
            r = subprocess.run([sys.executable, str(RAIZ / "kit" / "dimensoes.py"), "Mudar de emprego",
                                "--respostas", str(rj), "--saida", t], capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertTrue((Path(t) / "mudar-de-emprego.md").exists())

    def test_cli_sem_proximo_passo_sai_com_1(self):
        with tempfile.TemporaryDirectory() as t:
            rj = Path(t) / "r.json"
            rj.write_text(json.dumps(respostas(passo="")), encoding="utf-8")
            r = subprocess.run([sys.executable, str(RAIZ / "kit" / "dimensoes.py"), "x",
                                "--respostas", str(rj), "--saida", t], capture_output=True, text=True)
            self.assertEqual(r.returncode, 1)


if __name__ == "__main__":
    unittest.main()
