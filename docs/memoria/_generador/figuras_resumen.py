"""Figuras de síntesis para imprimir la memoria. Conserva los diagramas completos.

Fuentes: database/schema.sql, docs/diseno/casos-de-uso.md, ServicioCitas.java,
ServicioHorarios.java y docs/diagramas/_generador/diagrama_08_gantt.py.
Requiere reportlab y pdftoppm. No modifica los diagramas originales.
"""
from pathlib import Path
from io import BytesIO
import math
import subprocess
import tempfile
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor, white
from reportlab.lib.units import mm

OUT=Path(__file__).resolve().parent.parent/'figuras'
OUT.mkdir(exist_ok=True)
RED='#DD0426'; INK='#20252B'; GREY='#E8EBEF'

class Figure:
    def __init__(self,name,w,h):
        self.name,self.w,self.h=name,w,h
        self.buf=BytesIO(); self.c=Canvas(self.buf,pagesize=(w*mm,h*mm))
        self.c.setFillColor(white); self.c.rect(0,0,w*mm,h*mm,fill=1,stroke=0)
    def text(self,x,y,s,size=9,bold=False,color=INK,center=False):
        self.c.setFillColor(HexColor(color));self.c.setFont('Helvetica-Bold' if bold else 'Helvetica',size)
        fn=self.c.drawCentredString if center else self.c.drawString
        fn(x*mm,(self.h-y)*mm,s)
    def line(self,x1,y1,x2,y2,dash=False,arrow=False):
        c=self.c;c.setStrokeColor(HexColor(INK));c.setLineWidth(.65);c.setDash(2,2) if dash else c.setDash()
        c.line(x1*mm,(self.h-y1)*mm,x2*mm,(self.h-y2)*mm)
        if arrow:
            a=math.atan2(y2-y1,x2-x1)
            for da in (-.4,.4):
                xx=x2-2*math.cos(a+da);yy=y2-2*math.sin(a+da)
                c.line(x2*mm,(self.h-y2)*mm,xx*mm,(self.h-yy)*mm)
        c.setDash()
    def box(self,x,y,w,h,title,lines=(),size=9):
        c=self.c;c.setStrokeColor(HexColor(INK));c.setLineWidth(.6);c.setFillColor(white)
        c.rect(x*mm,(self.h-y-h)*mm,w*mm,h*mm,fill=1,stroke=1)
        c.setFillColor(HexColor(RED));c.rect(x*mm,(self.h-y-6)*mm,w*mm,6*mm,fill=1,stroke=0)
        self.text(x+2,y+4.4,title,size,bold=True,color='#FFFFFF')
        for i,s in enumerate(lines):self.text(x+2,y+10+4*i,s,size)
    def finish(self):
        self.c.showPage();self.c.save()
        with tempfile.TemporaryDirectory() as tmp:
            pdf=Path(tmp)/'figura.pdf';pdf.write_bytes(self.buf.getvalue())
            subprocess.run(['pdftoppm','-singlefile','-r','288','-png',str(pdf),str(OUT/self.name)],check=True)

f=Figure('02-er-resumen',77,101)
f.box(1,1,75,18,'usuarios',['PK id · usuario · teléfono','rol · estado · precio_corte'])
f.box(1,30,36,23,'invitaciones',['PK id · código','FK creada_por','FK usada_por'],8)
f.box(41,30,35,23,'citas',['PK id · FK cliente_id','fecha · estado','horas · precio'],8)
f.line(15,19,15,30,arrow=True);f.line(59,19,59,30,arrow=True)
f.text(17,27,'0..*',8);f.text(45,25,'1',8);f.text(61,27,'0..*',8)
f.text(1,58,'Por código: autor 1; usuario 0..1.',8)
f.box(1,63,75,14,'horarios_semanales',['PK id · día único · tramo · cupo · activo'],8.5)
f.box(1,82,75,14,'excepciones_dia',['PK id · fecha única · tipo · tramo · cupo'],8.5)
f.text(1,100,'PK: primaria. FK: foránea. Atributos resumidos.',8)
f.finish()

f=Figure('03-casos-resumen',77,101)
f.box(1,1,75,14,'Visitante',['UC01  Registrarse con código'])
f.box(1,20,75,14,'Usuario registrado',['UC02  Iniciar sesión'])
# Los recuadros agrupan permisos; la herencia se explica en el texto.
f.box(1,40,75,24,'Cliente',['UC03  Consultar disponibilidad','UC04  Solicitar cita','UC05  Gestionar mis citas'])
f.box(1,68,75,30,'Barbero',['UC06  Generar invitación','UC07  Aprobar o bloquear cliente','UC08  Gestionar solicitudes','UC09  Agenda · UC10 Horarios'],8.5)
f.text(2,101,'UC04 incluye UC03. Ambos roles usan UC02.',8)
f.finish()

f=Figure('01-arquitectura-resumen',160,48)
f.box(1,4,43,34,'APP ANDROID',['Java 17 · XML','MVVM · LiveData','Red en otro hilo','Token en Keystore'])
f.box(59,4,43,34,'API REST',['Java 21 · HttpServer','Enrutador > servicio','> repositorio','Token, rol y estado'])
f.box(117,4,42,34,'MYSQL',['Cinco tablas','Índice único','Transacciones','Usuario limitado'])
f.line(44,22,59,22,arrow=True);f.line(102,22,117,22,arrow=True)
f.text(51.5,18,'HTTP',8,center=True);f.text(51.5,28,'JSON',8,center=True)
f.text(109.5,18,'JDBC',8,center=True)
f.text(80,45,'La app conoce la API; solo la API conserva las credenciales de MySQL.',9,center=True)
f.finish()

f=Figure('08-gantt-resumen',160,44)
labels=['30 sep','9 oct','17 oct','25 oct','31 oct'];xs=[52,78,102,125,151]
for x,t in zip(xs,labels):f.text(x,5,t,8,center=True);f.line(x,7,x,34,dash=True)
for y,name,x1,x2 in [(11,'Inicio · 6 h',52,55),(18,'Diseño · 14 h',55,78),(25,'Desarrollo · 40 h',78,102),(32,'Cierre · 18 h',99,151)]:
    f.text(1,y+1,name,9)
    c=f.c;c.setLineWidth(1);c.setStrokeColor(HexColor(RED));c.setFillColor(HexColor(RED))
    if name.startswith('Cierre'):c.setDash(3,2)
    c.rect(x1*mm,(f.h-y-1)*mm,(x2-x1)*mm,3*mm,stroke=1,fill=0 if name.startswith('Cierre') else 1);c.setDash()
f.text(1,41,'Calendario de octubre de 2026. Cierre: previsión inicial. Total estimado: 78 h.',9)
f.finish()

f=Figure('04-clases-resumen',160,54)
f.box(1,1,75,23,'ServicioCitas',['pedir() · confirmar() · crearManual()','rechazar() · marcarAsistencia()','Cerrojo por fecha y reglas de la reserva'])
f.box(91,1,68,23,'ServicioHorarios',['tramoDe() · huecos()','estaEnHorizonte()','Disponibilidad y cupo'])
f.box(1,33,75,16,'RepositorioCitas (interfaz)',['contarActivas() · insertar()','horasOcupadas() · buscarPorId()'])
f.box(91,33,68,16,'BaseDatos',['enTransaccion()','Conexión, commit y rollback'])
f.line(76,13,91,13,arrow=True);f.line(36,24,36,33,arrow=True);f.line(76,23,91,33,arrow=True)
f.text(1,53,'Dependencias principales de la reserva; se omiten atributos y otras clases.',8)
f.finish()

f=Figure('06-secuencia-resumen',160,58)
for x,label in [(24,'ServicioCitas'),(81,'RepositorioCitas'),(139,'MySQL')]:
    f.box(x-20,1,40,7,label,size=8.5);f.line(x,8,x,47,dash=True)
f.text(1,14,'synchronized por fecha + transacción de BaseDatos',9,bold=True)
for y,x1,x2,label,dash in [(21,24,81,'contarActivas(fecha)',False),(26,81,139,'SELECT COUNT(*)',False),(31,139,24,'número de citas activas',True),(37,24,81,'insertar(cita pendiente)',False),(42,81,139,'INSERT; índice único',False),(47,139,24,'cita guardada',True)]:
    f.line(x1,y,x2,y,arrow=True,dash=dash);f.text((x1+x2)/2,y-1.8,label,8.3,center=True)
f.text(1,52,'BaseDatos confirma (COMMIT) antes de liberar el cerrojo.',9)
f.text(1,57,'Si falla una regla o la inserción: rollback y error de negocio.',9)
f.finish()
