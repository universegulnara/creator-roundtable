#!/usr/bin/env python3
"""
Автономный REST/HTTP микросервер «База Знаний Творца» (на стандартной библиотеке Python).
Работает без сторонних зависимостей. Запуск: python3 api_server.py
"""

import http.server
import socketserver
import os
import json
import urllib.parse

PORT = 8088
KB_DIR = os.path.dirname(os.path.abspath(__file__))

AUTHORS = {
    "lee": "02_voices/01_lee_vibrations.md",
    "gartseva": "02_voices/02_ekaterina_gartseva_yes.md",
    "architect": "02_voices/03_mental_architect.md",
    "talpis": "02_voices/04_leonid_talpis.md",
    "frank": "02_voices/05_emilia_frank.md",
    "mayskaya": "02_voices/06_marina_mayskaya.md"
}

def read_kb_file(rel_path):
    path = os.path.join(KB_DIR, rel_path)
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    return None

class CreatorKBHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path.strip("/")

        if path == "" or path == "api":
            self.send_json(200, {
                "name": "Creator Knowledge Base & Roundtable API",
                "endpoints": {
                    "/api/philosophy": "Фундаментальная мета-онтология и алгоритм творения",
                    "/api/matrix": "Сравнительная матрица 6 авторов",
                    "/api/voices": "Список доступных авторов",
                    "/api/voice/<author_id>": f"Голос и системный промпт автора ({', '.join(AUTHORS.keys())})",
                    "/api/roundtable": "Полный пакет для круглого стола"
                }
            })
            return

        if path == "api/philosophy":
            content = read_kb_file("01_core_philosophy.md")
            self.send_json(200, {"content": content})
            return

        if path == "api/matrix":
            content = read_kb_file("03_comparison_matrix.md")
            self.send_json(200, {"content": content})
            return

        if path == "api/voices":
            self.send_json(200, {"authors": list(AUTHORS.keys())})
            return

        if path.startswith("api/voice/"):
            author = path.replace("api/voice/", "")
            if author in AUTHORS:
                content = read_kb_file(AUTHORS[author])
                self.send_json(200, {"author": author, "content": content})
            else:
                self.send_json(404, {"error": f"Author '{author}' not found. Available: {list(AUTHORS.keys())}"})
            return

        if path == "api/roundtable":
            roundtable = {
                "philosophy": read_kb_file("01_core_philosophy.md"),
                "matrix": read_kb_file("03_comparison_matrix.md"),
                "voices": {k: read_kb_file(v) for k, v in AUTHORS.items()}
            }
            self.send_json(200, roundtable)
            return

        self.send_json(404, {"error": "Not found"})

    def send_json(self, status, data):
        body = json.dumps(data, ensure_ascii=False, indent=2).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

if __name__ == "__main__":
    with socketserver.TCPServer(("0.0.0.0", PORT), CreatorKBHandler) as httpd:
        print(f"🚀 Сервер Круглого Стола Творцов запущен на http://0.0.0.0:{PORT}")
        print("Доступен для любых агентов в локальной сети или через туннель (ngrok/Cloudflare).")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nСервер остановлен.")
