"""Genera DOCX y PDF con la plantilla oficial, LibreOffice y Poppler.

Uso: python3 montar_mac.py <salida.docx> <salida.pdf>
Necesita LibreOffice y pdftotext. No usa el Python de LibreOffice ni UNO.
Los números del índice se calculan sobre el PDF hasta estabilizarse.
"""
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unicodedata
from pathlib import Path

AQUI = Path(__file__).resolve().parent
PLANTILLA = AQUI.parent.parent / 'plantillas' / 'plantilla-memoria-dam-linea2.docx'
SOFFICE = '/Applications/LibreOffice.app/Contents/MacOS/soffice'


def norma(texto):
    texto = unicodedata.normalize('NFKD', texto).encode('ascii', 'ignore').decode()
    return re.sub(r'\s+', ' ', texto).strip().upper()


def paginas_de_titulos(pdf, titulos):
    texto = subprocess.run(['pdftotext', '-layout', str(pdf), '-'], capture_output=True,
                           text=True, check=True).stdout
    paginas = texto.rstrip('\f\n ').split('\f')
    resultado, actual = {}, 0
    for _, titulo in titulos:
        buscado = norma(titulo)
        for n in range(actual, len(paginas)):
            lineas = [norma(l) for l in paginas[n].splitlines() if l.strip()]
            # Admite títulos en hasta tres líneas. Las entradas del índice
            # llevan puntos y número, así que no pueden coincidir exactamente.
            candidatos = {' '.join(lineas[i:i+k]) for i in range(len(lineas)) for k in (1, 2, 3)}
            if buscado in candidatos:
                resultado[titulo] = n + 1
                actual = n
                break
        else:
            raise RuntimeError(f'No se encuentra el título en el PDF: {titulo}')
    return resultado, len(paginas)


def main():
    if len(sys.argv) != 3:
        sys.exit('Uso: python3 montar_mac.py <salida.docx> <salida.pdf>')
    destino_docx, destino_pdf = [Path(a).resolve() for a in sys.argv[1:]]
    if destino_docx == destino_pdf:
        sys.exit('Los destinos DOCX y PDF deben ser distintos.')
    # Todos los auxiliares y el perfil de LibreOffice son temporales propios.
    # No se sobrescriben los entregables hasta tener un índice estable.
    with tempfile.TemporaryDirectory(prefix='clandestino-memoria-') as tmp:
        carpeta = Path(tmp)
        docx, pdf = carpeta/'memoria.docx', carpeta/'memoria.pdf'
        mapa = carpeta/'paginas.json'
        previas = None
        for vuelta in range(6):
            args = [sys.executable, str(AQUI/'generar_word.py'), str(PLANTILLA), str(docx)]
            if mapa.exists():
                args.append(str(mapa))
            subprocess.run(args, check=True, capture_output=True, text=True)
            conversion = subprocess.run([
                SOFFICE, '-env:UserInstallation='+(carpeta/'perfil').as_uri(), '--headless',
                '--convert-to', 'pdf', '--outdir', str(carpeta), str(docx)
            ], capture_output=True, text=True, timeout=300)
            if conversion.returncode or not pdf.exists():
                raise RuntimeError('LibreOffice no pudo exportar el PDF:\n'+conversion.stdout+conversion.stderr)
            titulos = json.loads(docx.with_suffix('.titulos.json').read_text(encoding='utf-8'))
            paginas, total = paginas_de_titulos(pdf, titulos)
            print(f'Vuelta {vuelta + 1}: {total} páginas', flush=True)
            if (paginas, total) == previas:
                break
            previas = (paginas, total)
            mapa.write_text(json.dumps(paginas, ensure_ascii=False), encoding='utf-8')
        else:
            raise RuntimeError('El índice no se ha estabilizado; no se sustituyen los entregables.')
        for origen, destino in [(docx, destino_docx), (pdf, destino_pdf)]:
            destino.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(origen, destino)
        print(f'Listo: {destino_docx} y {destino_pdf} ({total} páginas)')


if __name__ == '__main__':
    main()
