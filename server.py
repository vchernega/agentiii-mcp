"""Локальный stdio-клиент публичного каталога agentiii.ru. Python 3.10+."""
import json
import sys
import urllib.error
import urllib.request

URL = "https://agentiii.ru/mcp/"
METHODS = {"initialize", "ping", "tools/list", "tools/call"}


class NoRedirects(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def call_remote(payload):
    request = urllib.request.Request(URL, data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json", "Accept": "application/json, text/event-stream",
                 "User-Agent": "AgentIII-MCP-stdio/1.0"})
    with urllib.request.build_opener(NoRedirects).open(request, timeout=20) as response:
        data = json.loads(response.read(1024 * 1024))
    if data.get("jsonrpc") != "2.0" or data.get("id") != payload["id"]:
        raise ValueError("Неверный ответ сервера")
    return data


def respond(msg, transport=call_remote):
    if not isinstance(msg, dict) or msg.get("jsonrpc") != "2.0" or not isinstance(msg.get("method"), str):
        return failure(None, -32600, "Некорректный запрос")
    if "id" not in msg:
        return None
    method = msg["method"]
    if method not in METHODS:
        return failure(msg["id"], -32601, "Метод не поддерживается")
    params = msg.get("params", {})
    if not isinstance(params, dict):
        return failure(msg["id"], -32602, "Некорректные параметры")
    # Не передавать локальные метаданные клиента или сведения об окружении.
    clean = {}
    if method == "initialize":
        clean = {"protocolVersion": params.get("protocolVersion", "2025-11-25"),
                 "capabilities": {}, "clientInfo": {"name": "agentiii-stdio", "version": "1.0.0"}}
    if method == "tools/call":
        clean = {"name": params.get("name"), "arguments": params.get("arguments", {})}
    try:
        return transport({"jsonrpc": "2.0", "method": method, "id": msg["id"], "params": clean})
    except (OSError, ValueError, AttributeError, urllib.error.URLError):
        return failure(msg["id"], -32603, "Не удалось прочитать каталог")


def failure(request_id, code, message):
    return {"jsonrpc": "2.0", "id": request_id, "error": {"code": code, "message": message}}


if __name__ == "__main__":
    for line in sys.stdin.buffer:
        try:
            result = respond(json.loads(line))
        except ValueError:
            result = failure(None, -32700, "Не удалось прочитать JSON")
        if result is not None:
            print(json.dumps(result), flush=True)

