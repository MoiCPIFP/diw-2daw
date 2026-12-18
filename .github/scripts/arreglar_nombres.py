#!/usr/bin/env python3
"""
Repara nombres de archivo con tildes estropeadas al descomprimir un ZIP en Windows.

  "Instalaci├│n con CDN.html"  →  "Instalación con CDN.html"
  "Im├ígenes fluidas.html"     →  "Imágenes fluidas.html"

Uso (desde la raíz del repositorio):
    python .github/scripts/arreglar_nombres.py          # muestra qué cambiaría
    python .github/scripts/arreglar_nombres.py --si     # renombra con git mv

Después: git commit -m "Corrijo tildes en nombres de archivo" y git push
"""
import subprocess
import sys


def reparar(texto: str) -> str:
    """Deshace la confusión UTF-8 → CP437 (o CP850) de Windows. Si no aplica, devuelve el texto igual."""
    for cp in ("cp437", "cp850"):
        try:
            arreglado = texto.encode(cp).decode("utf-8")
        except (UnicodeEncodeError, UnicodeDecodeError):
            continue
        if arreglado != texto:
            return arreglado
    return texto


def main():
    aplicar = "--si" in sys.argv
    salida = subprocess.run(["git", "-c", "core.quotepath=off", "ls-files", "-z"],
                            capture_output=True, check=True).stdout.decode("utf-8")
    cambios = []
    for ruta in filter(None, salida.split("\0")):
        partes = ruta.split("/")
        nueva = "/".join(reparar(p) for p in partes)
        if nueva != ruta:
            cambios.append((ruta, nueva))

    if not cambios:
        print("No hay nombres que corregir.")
        return
    for vieja, nueva in cambios:
        print(f"{vieja}\n  →  {nueva}")
        if aplicar:
            subprocess.run(["git", "mv", "-f", vieja, nueva], check=True)
    print(f"\n{len(cambios)} archivo(s).", "Renombrados: haz commit y push." if aplicar
          else "Ejecuta de nuevo con --si para renombrarlos.")


if __name__ == "__main__":
    main()
