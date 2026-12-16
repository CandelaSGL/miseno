"""Desde la raíz del repositorio, ejecutar python scripts/galeria.py con los tags disponibles."""
from pathlib import Path
from subprocess import check_output
import re, json
out = Path("galeria")
out.mkdir(exist_ok=True)
# Fuente, identificador, sección, título, descripción, ruta interactiva de la captura
entries = [
("2ae07ce","origen","Orígenes","La primera pantalla","La primera versión conservada abre con tres accesos grandes a Grupo, Recorridos y Proyectos.",""),
("8465ffc","cohesion","Orígenes","Los personajes llegan al aula","Los colores y los personajes empiezan a identificar las disciplinas en la interfaz docente.","[data-page=group]"),
("2767207","arbol","Orígenes","El primer árbol de contenidos","El aprendizaje se organiza en ramas dentro de la ficha del alumno. Aparece Reuniones.","[data-page=paths]|[data-ficha=tomi]|[data-arbol=tomi]"),
("2318abb","directo","Navegación","Entrada directa a Grupo","Se retira la pantalla inicial y la jornada comienza con la vista del grupo.",""),
("nav0","lateral","Navegación","A · Barra lateral","El comparador muestra las secciones en el lateral de la pantalla.",""),
("nav1","inferior","Navegación","B · Barra inferior","La navegación se acerca al borde inferior de la tablet. Esta variante se eligió para continuar.",""),
("nav2","contextual","Navegación","C · Menú contextual","Un botón despliega las opciones de navegación cuando la docente las necesita.",""),
("6468f3c","centro","Guio","Guio en el centro","El asistente ocupa el centro de la navegación. Las consultas se reúnen en un solo espacio.",""),
("708615e","dictado","Guio","Más aire y dictado","Se ajusta el tamaño del personaje y se revisa el dictado en español con permiso del usuario.","#nav [data-guio]"),
("4b28b50","guio","Guio","Un asistente para toda el aula","Guio se instala en el centro de la barra inferior. La docente puede consultarlo desde cualquier sección.","#nav [data-guio]"),
("Grupo-A","grilla","Grupo","Una tarjeta por alumno","La primera grilla reúne a veinte alumnos y permite comparar qué está haciendo cada uno.",""),
("Grupo-Hoy","hoy","Grupo","La jornada de cada niño","Los casos pendientes aparecen primero. Al tocar una tarjeta se despliega la secuencia individual del día.",".monitor"),
("Grupo-Animo","animo","Grupo","El ánimo en la grilla","Una expresión y una palabra distinguen el ánimo de cada niño de la prioridad de atención.",""),
("miseno-iii-2","grupo","Grupo","Grupo y Recorridos se conectan","Las veinte tarjetas conducen a fichas y recorridos propios. La docente puede pasar de una alerta al detalle del alumno.",""),
("miseno-iii-3-v1","panorama","Recorridos","Doce miradas sobre el aula","Los retratos permiten cambiar de alumno sin salir de Panorama. El árbol comparte espacio con la recomendación de Guio.","[data-page=paths]"),
("miseno-iii-3-v2","raices","Recorridos","Las raíces del aprendizaje","Los diamantes señalan contenidos mínimos. Cada nodo muestra su nivel y permite pedirle a Guio que lo refuerce.","[data-page=paths]|#tab-learning"),
("miseno-iii-4-v1","provisional","Planificación","El recorrido de mañana","Clara revisa la propuesta de Guio, consulta las evidencias y confirma el plan de cada alumno.","[data-page=paths]|[data-plan=plan]"),
("miseno-iii-4-v2","piezas","Planificación","Una jornada en piezas","Los bloques encastran y se pueden mover. El árbol lateral distingue los objetivos previstos de los aprendizajes registrados.","[data-page=paths]|[data-plan=plan]|[data-pane=tree]"),
("miseno-iii-4-v3","historial","Planificación","Decidir con antecedentes","Cada actividad reúne registros de distintas fechas. La selección múltiple permite ajustar varias piezas a la vez.","[data-page=paths]|[data-plan=plan]|[data-pane=proof]"),
("miseno-iii-4-v4","panel","Planificación","Más espacio para planificar","Un control circular recoge el panel lateral en pantallas grandes. La barra inferior gana contraste.","[data-page=paths]|[data-plan=plan]"),
("miseno-iii-5-v1","proyectos","Proyectos","Aprender en equipo","El recetario de la huerta conecta los aportes de cada niño con el árbol colectivo y las sesiones compartidas.","[data-page=projects]|[data-studio=huerta]|[data-sec=follow]"),
("miseno-iii-5-v2","portadas","Proyectos","Qué vamos a crear","Los símbolos y la producción esperada identifican cada proyecto. Los filtros y formularios comparten un menú táctil.","[data-page=projects]"),
("miseno-iii-3-v3","personalizados","Recorridos","Dos árboles para cada alumno","Historia y Geografía se incorporan al árbol del grado. Gastronomía, Dibujo, Música y Tecnología se exploran sin mínimos.","[data-page=paths]|[data-tab=learning]|[data-tree-mode=personal]"),
]
manifest=[]
for i,(ref,key,area,name,desc,path) in enumerate(entries,1):
    archive=ref.startswith('Grupo-')
    src='iteraciones/grupo/'+ref+'.html' if archive else 'index.html'
    revision='b733067' if archive else ref
    nav=ref.startswith('nav')
    if nav:
        src='iteraciones/Navegacion.html'
        revision='2318abb'
    sha=check_output(['git','rev-parse',revision]).decode().strip()
    html=Path(src).read_text() if nav else check_output(['git','show',sha+':'+src]).decode().replace('\r','')
    html,n=re.subn(r"KEY='[^']+'",f"KEY='miseno-galeria-{key}'",html)
    assert n==1
    if nav:
        html=html.replace('));choose(1)', '));choose('+ref[-1]+')')
    elif not archive:
        html=html.replace('img/','../img/')
    steps=path.split('|') if path else []
    if steps:
        html=html.replace('</body>','''<script>
if(location.hash==='#vista')addEventListener('load',()=>{
  for(const selector of %s)document.querySelector(selector)?.click()
})
</script></body>'''%json.dumps(steps))
    (out/(key+'.html')).write_text(html)
    directory=Path('versiones')/f'v{i:02}'
    directory.mkdir(parents=True,exist_ok=True)
    (directory/'index.html').write_text(html.replace('../img/','../../img/'))
    stage='Previa' if i<=3 else 'III.1' if i<=10 else 'III.2'
    if ref.startswith('miseno-'):stage=ref.removeprefix('miseno-').replace('iii-','III.').replace('-v',' · v')
    manifest.append(dict(id=key,title=name,description=desc,area=area,stage=stage,number=f'v{i:02}',source='../iteraciones/Navegacion.html' if nav else 'https://github.com/CandelaSGL/miseno/blob/'+sha+'/'+src))
(out/'versiones.js').write_text('const versiones = '+json.dumps(manifest,indent=2,ensure_ascii=False)+';\n')

base='https://candelasgl.github.io/miseno/'
links=[('Actual','Miseño · Docentes','../',base)]
for item in reversed(manifest):
    v=item['number']
    links.append((v,item['title'],v+'/',base+'versiones/'+v+'/'))
Path('versiones/enlaces.txt').write_text(''.join(f'{v} · {title} — {url}\n' for v,title,_,url in links))
rows=''.join(f'<a href="{path}"><b>{v}</b><strong>{title}</strong><span>{url}</span></a>\n' for v,title,path,url in links)
Path('versiones/index.html').write_text('''<!doctype html><html lang="es-AR"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1"><title>Versiones · Miseño</title>
<style>
body{background:#e9f6fc;color:#07394e;font:16px/1.5 system-ui;margin:5vh auto;padding:0 4%;max-width:970px}
h1{font-size:clamp(32px,5vw,52px);letter-spacing:-.05em;margin:12px 0}
a{color:#006781}nav{display:flex;gap:16px;align-items:center;flex-wrap:wrap;margin:24px 0}
button,b{border-radius:28px;background:#087795;color:white;padding:11px 18px;border:0;font:inherit;cursor:pointer}
main{background:white;border-radius:24px;overflow:hidden}
main a{padding:16px;display:grid;align-items:center;grid-template-columns:76px 1fr 1.55fr;gap:12px;text-decoration:none;color:inherit;border-bottom:1px solid #daeaf0}
main a:hover,main a:focus{background:#fff8da}b{text-align:center;background:#dbf2fa;color:#064d65;padding:5px;font:600 14px/1.6 monospace}
a:first-child b{background:#ffe692}span{font-size:14px;color:#00708c;text-decoration:underline;overflow-wrap:anywhere}
@media(max-width:890px){main a{grid-template-columns:62px minmax(0,1fr);gap:4px 10px}span{grid-column:2}}
</style>
<header>Miseño &nbsp; / &nbsp; Docentes</header><h1>Historial de versiones</h1>
La versión actual se actualiza con cada publicación. El archivo incluye las versiones anteriores y las pruebas de diseño, numeradas en orden cronológico. Las tres primeras son previas a este rediseño.
<nav><button>Copiar enlaces</button><a href="enlaces.txt">Ver lista en texto</a><a href="../galeria/">Galería con capturas ↗</a></nav>
<main>'''+rows+'''</main>
<script>
document.querySelector('button').onclick=async function(){
try{await navigator.clipboard.writeText([...document.querySelectorAll('main a')].map(a=>a.children[0].textContent+' · '+a.children[1].textContent+' — '+a.href).join('\\n'))
this.textContent='Enlaces copiados ✓'}catch{location.href='enlaces.txt'}}
</script></html>''')
