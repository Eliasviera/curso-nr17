# -*- coding: utf-8 -*-
"""Serve a pasta do curso na máquina local, sem cache.

    python servir.py [porta]        (padrão: 8791)

Diferente de `python -m http.server`, manda `Cache-Control: no-store` em tudo.
Sem isso o navegador reaproveita o mp3 antigo e a conferência da voz mostra a
versão errada — já aconteceu na revisão do NR-17.
"""
import http.server
import os
import sys


class SemCache(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-store, max-age=0")
        self.send_header("Pragma", "no-cache")
        super().end_headers()

    def log_message(self, fmt, *args):
        pass  # silencioso: o log enche a tela durante a conferência


def main():
    porta = int(sys.argv[1]) if len(sys.argv) > 1 else 8791
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    with http.server.ThreadingHTTPServer(("127.0.0.1", porta), SemCache) as srv:
        print(f"curso em http://127.0.0.1:{porta}/curso.html (sem cache)")
        srv.serve_forever()


if __name__ == "__main__":
    main()
