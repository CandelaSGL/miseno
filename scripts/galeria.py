"""Desde la raíz del repositorio, ejecutar python scripts/galeria.py con los tags disponibles."""
from pathlib import Path
from subprocess import check_output
import re, json
out = Path("galeria")
out.mkdir(exist_ok=True)
# Fuente, identificador, sección, título, descripción, ruta interactiva de la captura
entries = [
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
]
manifest=[]
for i,(ref,key,area,name,desc,path) in enumerate(entries,1):
    archive=ref.startswith('Grupo-')
    src='iteraciones/grupo/'+ref+'.html' if archive else 'index.html'
    revision='b733067' if archive else ref
    sha=check_output(['git','rev-parse',revision]).decode().strip()
    html=check_output(['git','show',sha+':'+src]).decode().replace('\r','')
    html,n=re.subn(r"KEY='[^']+'",f"KEY='miseno-galeria-{key}'",html)
    assert n==1
    if not archive:
        html=html.replace('img/','../img/')
    steps=path.split('|') if path else []
    if steps:
        html=html.replace('</body>','''<script>
if(location.hash==='#vista')addEventListener('load',()=>{
  for(const selector of %s)document.querySelector(selector)?.click()
})
</script></body>'''%json.dumps(steps))
    (out/(key+'.html')).write_text(html)
    stage="III.1" if i==1 else "III.2"
    if i>5:stage=ref.removeprefix('miseno-').replace('iii-','III.').replace('-v',' · v')
    manifest.append(dict(id=key,title=name,description=desc,area=area,stage=stage,number=f'{i:02}',source='https://github.com/CandelaSGL/miseno/blob/'+sha+'/'+src))
(out/'versiones.js').write_text('const versiones = '+json.dumps(manifest,indent=2,ensure_ascii=False)+';\n')
