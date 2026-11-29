#!/usr/bin/env python3
"""
cliente_mcp.py — el cliente MÁS PEQUEÑO que habla MCP con davinci-resolve-mcp.

MCP es JSON-RPC 2.0 sobre stdin/stdout: una línea = un mensaje.
Este fichero abre el servidor como subproceso, negocia, y llama herramientas.
"""
import json
import os
import re
import subprocess
import sys
import zipfile

REPO = os.environ.get("REPO", "/opt/repo")


class MCP:
    def __init__(self):
        self.p = subprocess.Popen(["node", f"{REPO}/bin/davinci-resolve-advanced-mcp.mjs"],
                                  stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                  stderr=subprocess.DEVNULL, text=True, bufsize=1,
                                  cwd=REPO)
        self.id = 0
        self._pide("initialize", {"protocolVersion": "2024-11-05", "capabilities": {},
                                  "clientInfo": {"name": "cliente-mcp", "version": "1.0"}})
        self._avisa("notifications/initialized")

    def _pide(self, metodo, params=None):
        self.id += 1
        msg = {"jsonrpc": "2.0", "id": self.id, "method": metodo}
        if params is not None:
            msg["params"] = params
        self.p.stdin.write(json.dumps(msg) + "\n")
        self.p.stdin.flush()
        while True:
            linea = self.p.stdout.readline()
            if not linea:
                raise SystemExit("el servidor cerró la conexión")
            obj = json.loads(linea)
            if obj.get("id") == self.id:
                if "error" in obj:
                    raise SystemExit(f"error MCP: {obj['error']}")
                return obj["result"]

    def _avisa(self, metodo):
        self.p.stdin.write(json.dumps({"jsonrpc": "2.0", "method": metodo}) + "\n")
        self.p.stdin.flush()

    def herramienta(self, nombre, **argumentos):
        r = self._pide("tools/call", {"name": nombre, "arguments": argumentos})
        texto = r["content"][0]["text"]
        try:
            return json.loads(texto)
        except json.JSONDecodeError:
            return texto

    def cerrar(self):
        self.p.terminate()


def cmd_tools(m):
    lista = m._pide("tools/list")["tools"]
    print(f"herramientas expuestas: {len(lista)}\n")
    for t in lista:
        primera = (t.get("description") or "").split("\n")[0][:64]
        print(f"  {t['name']:<16} {primera}")


def cmd_crear(m, salida, clip):
    r = m.herramienta("drp", action="create_empty_project",
                      args={"outputPath": salida, "timelineName": "Entrevista"})
    print(f"proyecto creado      {r['bytes']} bytes · timeline '{r['timelineName']}'")
    r = m.herramienta("drp", action="add_media_clip",
                      args={"outputPath": salida, "mediaFile": clip,
                            "spec": {"width": 1920, "height": 1080,
                                     "frameCount": 150, "fps": 25},
                            "durationFrames": 150})
    print(f"plano insertado      {r['bytes']} bytes · {os.path.basename(r['mediaFile'])}")


def cmd_grado(m, drp):
    r = m.herramienta("drp", action="extract_node_graphs", args={"drpPath": drp})
    print(f"proyecto             {os.path.basename(drp)}")
    print(f"planos en timeline   {r['totalClips']}")
    print(f"planos con grado     {r['clipsWithGrade']}\n")
    for g in r["graphs"]:
        d = m.herramienta("drx", action="parse", args={"content": g["drxContent"]})
        if not isinstance(d, dict) or "nodes" not in d:
            print("  (grado no decodificable)", str(d)[:120])
            continue
        params = sum(len(c.get("parameters", []))
                     for n in d["nodes"] for c in n.get("correctors", []))
        print(f"  plano   {g['clipId'][:8]}  {g['mediaFilePath']}")
        print(f"  nodos   {len(d['nodes'])}   parametros decodificados {params}")
        for n in d["nodes"]:
            tipos = ", ".join(c["typeName"] for c in n.get("correctors", [])) or "-"
            print(f"    nodo {n['index']}: {tipos}")
        print(f"  fidelidad  {d.get('valueFidelity', {}).get('level', '?')}")


def cmd_inyectar(m, drp, drx, salida):
    contenido = open(drx, encoding="utf-8").read()
    with zipfile.ZipFile(drp) as z:
        seq = [n for n in z.namelist() if n.startswith("SeqContainer/")][0]
        xml = z.read(seq).decode("utf-8", "replace")
    ids = re.findall(r'<Sm2TiVideoClip DbId="([0-9a-fA-F-]{36})"', xml)
    r = m.herramienta("drp", action="inject_grades",
                      args={"drpPath": drp, "outputPath": salida,
                            "grades": [{"clipId": ids[0], "drxContent": contenido}]})
    print(f"grados leidos        {r['gradeCount']}")
    print(f"planos modificados   {r['clipsInjected']}")
    if r.get("misses"):
        print(f"no encontrados       {len(r['misses'])}")


def cmd_diff(m, a, b):
    r = m.herramienta("drp", action="diff", args={"pathA": a, "pathB": b})
    s = r["summary"]
    print(f"{os.path.basename(a)}  ->  {os.path.basename(b)}")
    print(f"planos {s['clipsA']} vs {s['clipsB']} · cambios: {s['hasAnyChange']}")
    print(f"clip añadido  {r['addedClips']}")
    print(f"clip movido   {r['movedClips']}")
    print(f"grado cambiado {len(r['gradeChanges'])}")
    for g in r["gradeChanges"]:
        print(f"   {g.get('clipId', '')[:8]}  antes {str(g.get('beforeBodyHash'))[:12]}"
              f"  ahora {str(g.get('afterBodyHash'))[:12]}")
    for c in r["addedClips"]:
        print(f"   + {str(c)[:80]}")


def main():
    if len(sys.argv) < 2:
        raise SystemExit("uso: cliente_mcp.py tools|crear|grado|inyectar|diff ...")
    orden = sys.argv[1]
    args = [os.path.abspath(a) if a.endswith((".drp", ".drx", ".mp4")) else a
            for a in sys.argv[2:]]
    m = MCP()
    try:
        if orden == "tools":
            cmd_tools(m)
        elif orden == "crear":
            cmd_crear(m, args[0], args[1])
        elif orden == "grado":
            cmd_grado(m, args[0])
        elif orden == "inyectar":
            cmd_inyectar(m, args[0], args[1], args[2])
        elif orden == "diff":
            cmd_diff(m, args[0], args[1])
        else:
            raise SystemExit(f"orden desconocida: {orden}")
    finally:
        m.cerrar()


if __name__ == "__main__":
    main()
