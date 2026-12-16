const versiones = [
  {
    "id": "origen",
    "title": "La primera pantalla",
    "description": "La primera versión conservada abre con tres accesos grandes a Grupo, Recorridos y Proyectos.",
    "area": "Orígenes",
    "stage": "Previa",
    "number": "v01",
    "source": "https://github.com/CandelaSGL/miseno/blob/2ae07cee0abb73fcd563356c86a2b1daa515edda/index.html"
  },
  {
    "id": "cohesion",
    "title": "Los personajes llegan al aula",
    "description": "Los colores y los personajes empiezan a identificar las disciplinas en la interfaz docente.",
    "area": "Orígenes",
    "stage": "Previa",
    "number": "v02",
    "source": "https://github.com/CandelaSGL/miseno/blob/8465ffc6f55dcb71c38bbdf172d40c071a4039b3/index.html"
  },
  {
    "id": "arbol",
    "title": "El primer árbol de contenidos",
    "description": "El aprendizaje se organiza en ramas dentro de la ficha del alumno. Aparece Reuniones.",
    "area": "Orígenes",
    "stage": "Previa",
    "number": "v03",
    "source": "https://github.com/CandelaSGL/miseno/blob/27672073964c6cd17b484cb236448add044d1cf4/index.html"
  },
  {
    "id": "directo",
    "title": "Entrada directa a Grupo",
    "description": "Se retira la pantalla inicial y la jornada comienza con la vista del grupo.",
    "area": "Navegación",
    "stage": "III.1",
    "number": "v04",
    "source": "https://github.com/CandelaSGL/miseno/blob/2318abba22887f1a4eb489e305497456c2172fb0/index.html"
  },
  {
    "id": "lateral",
    "title": "A · Barra lateral",
    "description": "El comparador muestra las secciones en el lateral de la pantalla.",
    "area": "Navegación",
    "stage": "III.1",
    "number": "v05",
    "source": "../iteraciones/Navegacion.html"
  },
  {
    "id": "inferior",
    "title": "B · Barra inferior",
    "description": "La navegación se acerca al borde inferior de la tablet. Esta variante se eligió para continuar.",
    "area": "Navegación",
    "stage": "III.1",
    "number": "v06",
    "source": "../iteraciones/Navegacion.html"
  },
  {
    "id": "contextual",
    "title": "C · Menú contextual",
    "description": "Un botón despliega las opciones de navegación cuando la docente las necesita.",
    "area": "Navegación",
    "stage": "III.1",
    "number": "v07",
    "source": "../iteraciones/Navegacion.html"
  },
  {
    "id": "centro",
    "title": "Guio en el centro",
    "description": "El asistente ocupa el centro de la navegación. Las consultas se reúnen en un solo espacio.",
    "area": "Guio",
    "stage": "III.1",
    "number": "v08",
    "source": "https://github.com/CandelaSGL/miseno/blob/6468f3ce8137c5d9432b8e44835dbff47b2775b2/index.html"
  },
  {
    "id": "dictado",
    "title": "Más aire y dictado",
    "description": "Se ajusta el tamaño del personaje y se revisa el dictado en español con permiso del usuario.",
    "area": "Guio",
    "stage": "III.1",
    "number": "v09",
    "source": "https://github.com/CandelaSGL/miseno/blob/708615e36f4aeef188cf340b4719c21aeda2b991/index.html"
  },
  {
    "id": "guio",
    "title": "Un asistente para toda el aula",
    "description": "Guio se instala en el centro de la barra inferior. La docente puede consultarlo desde cualquier sección.",
    "area": "Guio",
    "stage": "III.1",
    "number": "v10",
    "source": "https://github.com/CandelaSGL/miseno/blob/4b28b50057ce10befddc7a57a3bb300204e5339d/index.html"
  },
  {
    "id": "grilla",
    "title": "Una tarjeta por alumno",
    "description": "La primera grilla reúne a veinte alumnos y permite comparar qué está haciendo cada uno.",
    "area": "Grupo",
    "stage": "III.2",
    "number": "v11",
    "source": "https://github.com/CandelaSGL/miseno/blob/b7330674428cadd0f1e1c0982f6b09c36dce3a23/iteraciones/grupo/Grupo-A.html"
  },
  {
    "id": "hoy",
    "title": "La jornada de cada niño",
    "description": "Los casos pendientes aparecen primero. Al tocar una tarjeta se despliega la secuencia individual del día.",
    "area": "Grupo",
    "stage": "III.2",
    "number": "v12",
    "source": "https://github.com/CandelaSGL/miseno/blob/b7330674428cadd0f1e1c0982f6b09c36dce3a23/iteraciones/grupo/Grupo-Hoy.html"
  },
  {
    "id": "animo",
    "title": "El ánimo en la grilla",
    "description": "Una expresión y una palabra distinguen el ánimo de cada niño de la prioridad de atención.",
    "area": "Grupo",
    "stage": "III.2",
    "number": "v13",
    "source": "https://github.com/CandelaSGL/miseno/blob/b7330674428cadd0f1e1c0982f6b09c36dce3a23/iteraciones/grupo/Grupo-Animo.html"
  },
  {
    "id": "grupo",
    "title": "Grupo y Recorridos se conectan",
    "description": "Las veinte tarjetas conducen a fichas y recorridos propios. La docente puede pasar de una alerta al detalle del alumno.",
    "area": "Grupo",
    "stage": "III.2",
    "number": "v14",
    "source": "https://github.com/CandelaSGL/miseno/blob/aae0c89f32eb871c538144ebd455fc71d7754f25/index.html"
  },
  {
    "id": "panorama",
    "title": "Doce miradas sobre el aula",
    "description": "Los retratos permiten cambiar de alumno sin salir de Panorama. El árbol comparte espacio con la recomendación de Guio.",
    "area": "Recorridos",
    "stage": "III.3 · v1",
    "number": "v15",
    "source": "https://github.com/CandelaSGL/miseno/blob/b2f3da63d258d514c25d21b6e77b9e43abfedaac/index.html"
  },
  {
    "id": "raices",
    "title": "Las raíces del aprendizaje",
    "description": "Los diamantes señalan contenidos mínimos. Cada nodo muestra su nivel y permite pedirle a Guio que lo refuerce.",
    "area": "Recorridos",
    "stage": "III.3 · v2",
    "number": "v16",
    "source": "https://github.com/CandelaSGL/miseno/blob/6ff211bb1da397492bb355ba8dc3322685105730/index.html"
  },
  {
    "id": "provisional",
    "title": "El recorrido de mañana",
    "description": "Clara revisa la propuesta de Guio, consulta las evidencias y confirma el plan de cada alumno.",
    "area": "Planificación",
    "stage": "III.4 · v1",
    "number": "v17",
    "source": "https://github.com/CandelaSGL/miseno/blob/1e763cf1760843f94dad1667a1ce42bb10b5ac74/index.html"
  },
  {
    "id": "piezas",
    "title": "Una jornada en piezas",
    "description": "Los bloques encastran y se pueden mover. El árbol lateral distingue los objetivos previstos de los aprendizajes registrados.",
    "area": "Planificación",
    "stage": "III.4 · v2",
    "number": "v18",
    "source": "https://github.com/CandelaSGL/miseno/blob/c4e8e11c3c059974d35f23d8d10a9abc099c5241/index.html"
  },
  {
    "id": "historial",
    "title": "Decidir con antecedentes",
    "description": "Cada actividad reúne registros de distintas fechas. La selección múltiple permite ajustar varias piezas a la vez.",
    "area": "Planificación",
    "stage": "III.4 · v3",
    "number": "v19",
    "source": "https://github.com/CandelaSGL/miseno/blob/fd4dc9586c05c444bd8cddad0baa8df7050175e1/index.html"
  },
  {
    "id": "panel",
    "title": "Más espacio para planificar",
    "description": "Un control circular recoge el panel lateral en pantallas grandes. La barra inferior gana contraste.",
    "area": "Planificación",
    "stage": "III.4 · v4",
    "number": "v20",
    "source": "https://github.com/CandelaSGL/miseno/blob/4b5ab5e558ac3ff7cfbf56c001f274459d9245ff/index.html"
  },
  {
    "id": "proyectos",
    "title": "Aprender en equipo",
    "description": "El recetario de la huerta conecta los aportes de cada niño con el árbol colectivo y las sesiones compartidas.",
    "area": "Proyectos",
    "stage": "III.5 · v1",
    "number": "v21",
    "source": "https://github.com/CandelaSGL/miseno/blob/6d54d704c744c497c030aacf379c2ab7314efdef/index.html"
  },
  {
    "id": "portadas",
    "title": "Qué vamos a crear",
    "description": "Los símbolos y la producción esperada identifican cada proyecto. Los filtros y formularios comparten un menú táctil.",
    "area": "Proyectos",
    "stage": "III.5 · v2",
    "number": "v22",
    "source": "https://github.com/CandelaSGL/miseno/blob/f87979f56752bfcd288034341d4a76ebc3708f19/index.html"
  },
  {
    "id": "personalizados",
    "title": "Dos árboles para cada alumno",
    "description": "Historia y Geografía se incorporan al árbol del grado. Gastronomía, Dibujo, Música y Tecnología se exploran sin mínimos.",
    "area": "Recorridos",
    "stage": "III.3 · v3",
    "number": "v23",
    "source": "https://github.com/CandelaSGL/miseno/blob/966d2c40b4c3cd2be681cb917b43103cd1ac1f9b/index.html"
  }
];
