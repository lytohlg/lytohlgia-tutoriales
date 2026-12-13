# Tutoriales de automatización con Python — @lytohlgIA

Aquí está, **por separado para cada vídeo**, exactamente el código que se ejecuta en el vídeo del
canal [@lytohlgIA](https://www.youtube.com/@lytohlgIA). El objetivo es simple: que puedas
**reproducir** lo que ves, no solo verlo.

Una carpeta = un vídeo. Dentro de cada carpeta tienes los scripts y un `README.md` con el paso a
paso, escrito para que lo siga alguien que empieza de cero.

## Índice de vídeos

<!-- INDICE:INICIO -->

| Fecha | Vídeo | Carpeta | Credenciales |
|---|---|---|---|
| 2026-10-11 | [SkillCorpus: 222 skills de agente filtradas y buscables con Python](https://www.youtube.com/watch?v=0FCGz3RKs1A) | [`videos/skillcorpus`](videos/skillcorpus) | no |
| 2026-10-13 | Avisos de stock bajo con Python: inventario real en Docker | [`videos/stock-ssm`](videos/stock-ssm) | no |
| 2026-10-14 | [invoice2data: extrae datos de facturas PDF a CSV con Python (instalado y probado)](https://www.youtube.com/watch?v=F-qetN02DJ0) | [`videos/invoice2data-facturas`](videos/invoice2data-facturas) | no |
| 2026-10-15 | restic: restaurar y comparar para saber si tu copia sirve | [`videos/restic-verificar-copia`](videos/restic-verificar-copia) | no |
| 2026-10-16 | imap_tools: convierte correos en tareas con Python | [`videos/correo-a-tareas`](videos/correo-a-tareas) | no |
| 2026-10-17 | SQL Explorer: que el informe de excepciones te llegue solo | [`videos/informes-excepciones-por-correo`](videos/informes-excepciones-por-correo) | no |
| 2026-10-18 | PaddleOCR: busca dentro de tus PDF escaneados con Python | [`videos/paddleocr-documentos-escaneados`](videos/paddleocr-documentos-escaneados) | no |
| 2026-10-19 | InvenTree: controla el stock de tus componentes con Python | [`videos/inventree-stock-minimos`](videos/inventree-stock-minimos) | no |
| 2026-10-20 | OCRmyPDF: convierte un PDF escaneado en texto que se puede buscar | [`videos/ocr-escaneos-buscables`](videos/ocr-escaneos-buscables) | no |
| 2026-10-21 | PyMuPDF: borra el texto privado de un PDF de verdad | [`videos/pymupdf-borrar-datos-pdf`](videos/pymupdf-borrar-datos-pdf) | no |
| 2026-10-22 | pypdf: detecta PDFs faltantes antes de unir y cifrar | [`videos/pypdf-expediente-completo`](videos/pypdf-expediente-completo) | no |
| 2026-10-23 | python-docx: rellena contratos de Word sin dejar marcadores | [`videos/docx-contratos-por-cliente`](videos/docx-contratos-por-cliente) | no |
| 2026-10-24 | pdfplumber: extrae las tablas de un PDF a CSV sin copiar | [`videos/pdfplumber-tablas-a-csv`](videos/pdfplumber-tablas-a-csv) | no |
| 2026-10-25 | httpx: descargas que no te mienten | [`videos/httpx-descargas-que-no-mienten`](videos/httpx-descargas-que-no-mienten) | no |
| 2026-10-26 | [MLflow: nunca pierdas el modelo que funcionó](https://www.youtube.com/watch?v=sHIx46I1c6U) | [`videos/mlflow-experimentos-que-no-se-pierden`](videos/mlflow-experimentos-que-no-se-pierden) | no |
| 2026-10-27 | [APScheduler: tareas en Python que no se pisan y sobreviven al reinicio](https://www.youtube.com/watch?v=MJMb5aM5IsM) | [`videos/apscheduler-tareas-que-no-se-pisan`](videos/apscheduler-tareas-que-no-se-pisan) | no |
| 2026-10-28 | [WeasyPrint: facturas en PDF desde HTML y CSS, sin maquetar a mano](https://www.youtube.com/watch?v=nWU3KRvf-gA) | [`videos/weasyprint-facturas-en-pdf`](videos/weasyprint-facturas-en-pdf) | no |
| 2026-10-29T08:30:00+01:00 | [pre-commit: tu clave privada se para antes del commit](https://www.youtube.com/watch?v=qRrHe-H-9Dc) | [`videos/precommit-clave-fuera-del-commit`](videos/precommit-clave-fuera-del-commit) | no |
| 2026-10-30 | [Jinja: el mismo informe para cada cliente sin copiar y pegar](https://www.youtube.com/watch?v=i1yBBzVvcPg) | [`videos/jinja-informes-por-cliente`](videos/jinja-informes-por-cliente) | no |
| 2026-10-31 08:30 | [ha-mcp: tu IA controla tu casa sin integraciones a mano](https://www.youtube.com/watch?v=-NEncJCkoTo) | [`videos/ha-mcp-casa-ia`](videos/ha-mcp-casa-ia) | sí |
| 2026-11-02 | [Home Assistant: aviso automático cuando el salón pasa de 30 grados](https://www.youtube.com/watch?v=XMTYriIhrh0) | [`videos/home-assistant-automatizacion-umbral`](videos/home-assistant-automatizacion-umbral) | no |
| 2026-11-04 | [Mira qué manda tu agente al modelo, byte a byte (llmux)](https://www.youtube.com/watch?v=Q-LwEgWqWIw) | [`videos/llmux-gateway-observabilidad`](videos/llmux-gateway-observabilidad) | no |
| 2026-11-05 | [Airflow: un informe de ventas en cuatro pasos, sin que el ultimo corra con datos a medias](https://www.youtube.com/watch?v=G2XEShgxey4) | [`videos/airflow-informe-ventas`](videos/airflow-informe-ventas) | no |
| 2026-11-06 | [Horizon: tu radar de noticias con IA, filtrado y puntuado (Python)](https://www.youtube.com/watch?v=NMNQecl8Gpc) | [`videos/horizon-boletin-noticias-ia`](videos/horizon-boletin-noticias-ia) | sí |
| 2026-11-07 | [Cómo detectar el código falso que escribe una IA (Python)](https://www.youtube.com/watch?v=E8DbJUkQSGk) | [`videos/hardware-in-the-loop-gates`](videos/hardware-in-the-loop-gates) | no |
| 2026-11-08 | [Tres agentes de IA en el mismo repositorio sin pisarse](https://www.youtube.com/watch?v=AnYcbHj1oEo) | [`videos/squadra-agentes-sin-pisarse`](videos/squadra-agentes-sin-pisarse) | no |
| 2026-11-09 | [Pon los números de tu negocio en un JSON y el script te dice si pierdes dinero](https://www.youtube.com/watch?v=sv88ObaZNPI) | [`videos/founder-skill`](videos/founder-skill) | no |
| 2026-11-10 | [Blackbird: en qué 653 webs existe tu nombre de usuario (y cuáles no eres tú)](https://www.youtube.com/watch?v=AXMac6W-4BY) | [`videos/blackbird-huelle-digital`](videos/blackbird-huelle-digital) | no |
| 2026-11-11 | [Encuentra lo que repites en tu historial de IA y tapa tus claves](https://www.youtube.com/watch?v=k26qnR9j3v4) | [`videos/faq-shortcuts`](videos/faq-shortcuts) | no |
| 2026-11-12 | [Panda Router: elige modelo por tarea y por coste, no por moda](https://www.youtube.com/watch?v=PjonO0Tfb_A) | [`videos/panda-router-elegir-modelo-por-tarea`](videos/panda-router-elegir-modelo-por-tarea) | no |
| 2026-11-13 | [Scrapy: reunir un catalogo entero en un CSV sin escribir un bucle](https://www.youtube.com/watch?v=cKDdsc-qa-I) | [`videos/scrapy-catalogo-csv`](videos/scrapy-catalogo-csv) | no |
| 2026-11-14 | [Tu IA no puede navegar: 6 llamadas de Claude Quickstarts, una por una](https://www.youtube.com/watch?v=WMUQhMSWVn0) | [`videos/ia-navegador-claude-quickstarts`](videos/ia-navegador-claude-quickstarts) | no |
| 2026-11-15 | [Photon: lo que tu web expone sin que lo sepas](https://www.youtube.com/watch?v=ngik7bWp1pY) | [`videos/photon-audita-tu-web`](videos/photon-audita-tu-web) | no |
| 2026-11-16T07:30:00Z | [Automatiza la prueba de tu formulario web con Playwright Python](https://www.youtube.com/watch?v=Q0gd8F1mofg) | [`videos/playwright-formulario`](videos/playwright-formulario) | no |
| 2026-11-17T08:30:00+01:00 | [Textual: ve qué falla en un proceso largo sin leer 240 líneas](https://www.youtube.com/watch?v=YVsTs-_5fdw) | [`videos/textual-proceso-largo`](videos/textual-proceso-largo) | no |
| 2026-11-18T07:30:00Z | [Alembic: cambia tu base de datos sin perder datos (tutorial Python)](https://www.youtube.com/watch?v=f0Ogqt-rjb0) | [`videos/alembic-migraciones`](videos/alembic-migraciones) | no |
| 2026-11-19T07:30:00Z | [mypy: encuentra el error antes de ejecutar el programa (Python)](https://www.youtube.com/watch?v=xSpjgij7Afc) | [`videos/mypy-tipos-antes-de-ejecutar`](videos/mypy-tipos-antes-de-ejecutar) | no |
| 2026-11-20 | [OpenCV en Python: contar piezas en una foto y que el número cuadre](https://www.youtube.com/watch?v=EZpRUR2iLo0) | [`videos/contar-piezas-fotos-opencv`](videos/contar-piezas-fotos-opencv) | no |
| 2026-11-21 | [Genera diagramas UML desde tu código Python con Gaphor](https://www.youtube.com/watch?v=dv_E8peAcCQ) | [`videos/diagramas-uml-python-gaphor`](videos/diagramas-uml-python-gaphor) | no |
| 2026-11-22 | [Celery: ejecuta tareas lentas sin bloquear tu web](https://www.youtube.com/watch?v=HZyUmColMeg) | [`videos/celery-trabajo-fuera-de-la-peticion`](videos/celery-trabajo-fuera-de-la-peticion) | no |
| 2026-11-23 | [Mira qué esconde tu CSV antes de analizarlo con ydata-profiling](https://www.youtube.com/watch?v=KsDCMRImyIw) | [`videos/perfilar-antes-de-analizar`](videos/perfilar-antes-de-analizar) | no |
| 2026-11-24 | [Automatiza 300 fotos de producto con Pillow en minutos](https://www.youtube.com/watch?v=RM3FOc9362Y) | [`videos/pillow-300-fotos-iguales`](videos/pillow-300-fotos-iguales) | no |
| 2026-11-25 | [Tu script en un programa que corre sin Python (PyInstaller)](https://www.youtube.com/watch?v=RqYgI1li3ME) | [`videos/pyinstaller-tu-script-sin-python`](videos/pyinstaller-tu-script-sin-python) | no |
| 2026-11-26 | [Mis tests pasaban en verde y no probaban nada: ub-mode de Uncle Bob](https://www.youtube.com/watch?v=LLV2F5kRHUg) | [`videos/ub-mode-tres-jueces`](videos/ub-mode-tres-jueces) | no |
| 2026-11-27 | [Entrenar tu propia IA sin GPU: lo probé con MiniMind](https://www.youtube.com/watch?v=eV_vgv8yqcU) | [`videos/minimind-coste-real`](videos/minimind-coste-real) | no |
| 2026-11-28 | [El validador dijo OK y guardó una fecha que no existe: pydantic](https://www.youtube.com/watch?v=yFYy8AAmULw) | [`videos/pydantic-dato-malo`](videos/pydantic-dato-malo) | no |
| 2026-11-29 | [Plotly: tu CSV en un gráfico interactivo que se abre en el navegador](https://www.youtube.com/watch?v=LVpNJc6kz5k) | [`videos/plotly-csv-interactivo`](videos/plotly-csv-interactivo) | no |
| 2026-11-30 | [Un panel que vigila tu red doméstica (Vantage)](https://www.youtube.com/watch?v=fv-ANi5DAWM) | [`videos/vantage-panel-homelab`](videos/vantage-panel-homelab) | no |
| 2026-11-30 | [paramiko: revisa tus servidores por SSH en paralelo y avisa cuál falló](https://www.youtube.com/watch?v=T0rxjR63H7c) | [`videos/paramiko-revisar-servidores-ssh`](videos/paramiko-revisar-servidores-ssh) | no |
| 2026-12-01 | [Deja de escribir SQL a mano con SQLAlchemy](https://www.youtube.com/watch?v=P6KEOA8qOPI) | [`videos/sqlalchemy-orm-python`](videos/sqlalchemy-orm-python) | no |
| 2026-12-02 | [Cómo automatizar tus facturas con Odoo y Python](https://www.youtube.com/watch?v=iCtCnvLXVgc) | [`videos/odoo-facturas-desde-python`](videos/odoo-facturas-desde-python) | no |
| 2026-12-03 | [Una clave de API para todos mis agentes, y ninguno la ve (treg)](https://www.youtube.com/watch?v=U-kgBHZEXDY) | [`videos/treg-claves-agentes`](videos/treg-claves-agentes) | no |
| 2026-12-04 | [Leer y editar tu proyecto de DaVinci Resolve sin abrirlo (davinci-resolve-mcp)](https://www.youtube.com/watch?v=wXubVJyZzFI) | [`videos/davinci-resolve-sin-abrirlo`](videos/davinci-resolve-sin-abrirlo) | no |
| 2026-12-05 | [Tu script no avisa cuando escribes mal una opción: Typer lo rechaza por ti](https://www.youtube.com/watch?v=l-C6PFP4w_I) | [`videos/cli-de-gastos-sin-categorias-fantasma`](videos/cli-de-gastos-sin-categorias-fantasma) | no |
| 2026-12-07 | [Genera los QR de tu wifi y comprueba que se leen con python-qrcode](https://www.youtube.com/watch?v=ejMCar1pVIc) | [`videos/qr-codigos-que-se-leen`](videos/qr-codigos-que-se-leen) | no |
| 2026-12-08 | [Tu CSV de 12.000 filas, consultado con SQL: sqlite-utils](https://www.youtube.com/watch?v=2rtB74kKqtE) | [`videos/sqlite-utils-csv-a-sql`](videos/sqlite-utils-csv-a-sql) | no |
| 2026-12-09 | [Dale ojos a tu agente de IA con Agent Reach: GitHub, YouTube y webs sin APIs](https://www.youtube.com/watch?v=H0jlIvDGpqQ) | [`videos/agent-reach-ojos-para-tu-agente`](videos/agent-reach-ojos-para-tu-agente) | no |
| 2026-12-10 | [pytesseract: convierte las fotos de tus tickets en una tabla de gastos, sin teclear](https://www.youtube.com/watch?v=naj-Q2_swXo) | [`videos/ocr-tickets-pytesseract`](videos/ocr-tickets-pytesseract) | no |

<!-- INDICE:FIN -->

## Cómo probamos estos materiales

Ninguna carpeta se publica sin pasar por una prueba real. El procedimiento es siempre el mismo y
está dentro de cada carpeta para que lo repitas tú:

1. **Se construye un entorno limpio** con `entorno/Dockerfile` (imagen base + dependencias con
   versiones fijadas). Nada de «en mi máquina funcionaba».
2. **Se ejecuta la demo dentro de un contenedor sin privilegios**, con la carpeta montada en
   **solo lectura** y una copia de trabajo en `/tmp`: así el script no puede tocar el original.
3. **Se comprueba el resultado**, no solo que el comando termine: si el material dice que genera
   un fichero o imprime algo concreto, eso es lo que tiene que aparecer.
4. El fichero `pruebas/pruebas.sh` de cada carpeta es exactamente esa prueba. Si a ti te funciona
   y a nosotros nos funcionaba, estamos hablando del mismo entorno.

Por eso cada `README.md` trae los requisitos de **hardware y software**, el **entorno de pruebas**
con sus comandos y la explicación de **qué hace cada fichero**. Si algo no está explicado, no se
publica: ese es el criterio de la casa.

## Cómo usar una carpeta

1. Entra en la carpeta del vídeo que quieras reproducir (columna *Carpeta* del índice).
2. Lee su `README.md` de arriba abajo: indica los requisitos, los pasos y el resultado esperado.
3. Si el material necesita claves de algún servicio, lo dice en la sección *Coste y credenciales*
   y trae un `.env.example` para que pongas las tuyas. **Nunca escribas una clave dentro de un
   script**: se lee de una variable de entorno.

## Reglas de este repositorio

- **Nada de datos personales ni credenciales.** Ni claves, ni rutas privadas, ni correos, ni nada
  que identifique a nadie. Si necesitas una clave, la pones tú en tu `.env` (que está ignorado
  por Git).
- **Código real, no decorativo.** Es el que se ejecuta en el vídeo, con rutas relativas y
  variables de entorno.
- **Un vídeo, una carpeta.** Si algo no funciona, abre una incidencia y se corrige.
- El código de terceros que se use se enlaza a su repositorio y a su licencia: no se copia aquí.

## Licencia

MIT. Puedes usar, modificar, vender y redistribuir este código como quieras. Ver
[`LICENSE`](LICENSE).

## Plantilla

Si quieres ver la estructura que sigue cada carpeta, mira [`_PLANTILLA`](_PLANTILLA): es la misma
que se usa para preparar cada vídeo antes de grabarlo.
