# Analytics

> **Dónde está usted en el manual.** Este es un capítulo de
> **Salida e infraestructura**, un acompañante de
> [Streams](./STREAMS.md). Streams cubre la *configuración* de sus
> salidas y su supervisión en vivo; este capítulo cubre el
> **espejo retrovisor** — qué salió realmente al aire y cuántas
> personas escuchaban mientras tanto.

El menú **Analytics** de la barra de navegación agrupa nueve
páginas:

| Página | Pregunta que responde |
|---|---|
| **Playout History** | ¿Qué emitió realmente la emisora, minuto a minuto? |
| **History Templates** | ¿Qué columnas debe registrar y exportar el registro de emisión? |
| **Listener Stats** | ¿Cuántos oyentes estaban conectados a cada flujo, a lo largo del tiempo? |
| **Estadísticas de oyentes por programa** | ¿Qué audiencia logró cada *programa*? |
| **Music by Country** (Música por país) | ¿De dónde viene la música emitida (cuota musical)? Un año cada vez, CSV. Véase § 7 (desde el 2026-11-08). |
| **Programme Minutes** (Minutos de programa) | ¿Cuántos minutos de producciones propias salieron al aire en un año? Un año cada vez, CSV. Véase § 5 (desde el 2026-11-03; hasta el 2026-11-04 parte del «Yearly Report», el informe anual). |
| **People Involved** (Participantes) | ¿Cuántas personas hicieron las producciones propias de la emisora en un año? Véase § 6 y [Archivo](./ARCHIVING.md) § 6 (desde el 2026-11-03, entrada de menú propia desde el 2026-11-04). |
| **Archive Status** (estado del archivo) | ¿Llegó cada episodio a cba.media? Subidas en curso y en espera, lo que tiene por delante el archivo automático, problemas, historial, CSV. Véase [Archivo](./ARCHIVING.md) § 7 (desde el 2026-11-04). |
| **Listen Again** (escucha diferida) | ¿Cuántas veces se reprodujeron los episodios en el reproductor de escucha diferida RASTAREWIND? Aparece en cuanto su interruptor está activado. Véase § 8 (desde 2026-12-10). |

Las dos primeras existen para la **rendición de cuentas** —
informes de derechos de autor, registros para el regulador,
llamadas del tipo «¿qué canción sonó a las 14:32?». Las dos
últimas existen para **decisiones de programación** — qué franjas
y programas atraen realmente audiencia.

---

## 1. Playout History

**Analytics → Playout History** muestra todo lo que el motor de
emisión envió realmente al aire, sin importar cómo llegó a la
parrilla (programa del calendario, Auto DJ, override manual, DJ en
vivo).

Arriba, un **selector de rango de fecha/hora** con **Filtrar historial** limita cada vista a una ventana — por defecto, el día
actual.

Debajo, tres pestañas (los DJ solo ven la tercera, con los programas
que presentan; allí añaden, editan y eliminan entradas - los Program
Managers y los Admins editan todas las entradas):

* **Hoja de Registro** — el registro bruto de emisión, una fila por
  elemento reproducido, con su hora de inicio / fin y las columnas
  de metadatos que define su plantilla activa (véase §2). Esta es
  la vista que se exporta para las sociedades de gestión de
  derechos.
* **Resumen de Archivos** — la misma ventana agregada **por pista**:
  cuántas veces sonó cada archivo en el período. Ordenable por
  cualquier columna.
* **Resumen de Shows** — la misma ventana agrupada **por
  episodio**. Despliegue un programa para ver qué sonó dentro.

> **Consejo para el operador.** El Log Sheet registra lo que
> reprodujo el *motor*. Un DJ en vivo hablando sobre el flujo no
> deja filas aquí — solo se registra la reproducción de archivos y
> webstreams.

> **Cómo funciona por dentro.** El servicio de playout escribe una
> fila por elemento emitido en `cc_playout_history` (más
> `cc_playout_history_metadata`) en el momento en que el elemento
> comienza. Las tres pestañas son vistas DataTables sobre
> `/playouthistory/{playout-history-feed,file-history-feed,show-history-feed}`,
> todas filtradas en el servidor según el rango elegido.

> **Una pista borrada conserva su historial (desde 2026-10-08).** Cada
> fila de archivo lleva título, creador, duración, compositor y
> copyright del momento de la emisión. Borrar la pista de la biblioteca
> solo vacía la referencia al archivo; la fila se queda y se muestra a
> partir de esos valores - igual que las filas de webstream y line-in.
> La pestaña *File Summary* cuenta las pistas que aún existen. Antes,
> LibreTime borraba las filas junto con la pista.

---

## 2. History Templates

**Analytics → History Templates** controla **qué columnas de
metadatos** registran y muestran el Log Sheet y el File Summary.
Existen dos tipos de plantilla — **Log Sheet Template** y **File
Summary Template** — y exactamente una de cada tipo es la
plantilla predeterminada activa.

Añada campos por nombre y tipo (cadena / entero / fecha …),
ordénelos y pulse **Establecer plantilla predeterminada**. Las filas nuevas del
historial registran los campos de la plantilla activa *en el
momento de la emisión*; cambiar de plantilla no reescribe las
filas antiguas.

> **Consejo para el operador.** Configure su plantilla **una vez,
> antes** de necesitar su primer informe de derechos, y luego no
> la toque. Los campos de serie (artista, título, fecha/hora de
> emisión) satisfacen la mayoría de las obligaciones de reporte.

---

## 3. Listener Stats

**Analytics → Listener Stats** grafica el número de **oyentes
conectados simultáneamente por punto de montaje** en el rango
elegido, una línea de color por montaje (p. ej. `rastatime`,
`rastatime-aac`). Use el mismo selector de fecha/hora que en
Playout History; las casillas de la leyenda muestran u ocultan
cada montaje.

Las cifras provienen de su servidor de streaming, por lo que
cuentan oyentes *directos* del flujo. Los oyentes detrás de un
relay, CDN o agregador aparecen como **una sola** conexión.

> **Cómo funciona por dentro.** El servicio de playout consulta
> cada **120 segundos** el `/admin/stats.xml` de cada servidor
> Icecast configurado, con las credenciales de administrador de la
> configuración de ese flujo, y guarda un punto de datos por
> montaje en `cc_listener_count`. Solo se consultan los flujos
> cuyo **Contraseña administrativa** está definido en **Settings → Streams**;
> los flujos sin contraseña se omiten con una advertencia en
> `logs/playout.log`.
> *(Restaurado en Windows en RASTATIME 2026-08-30 — en versiones
> anteriores este gráfico quedaba vacío porque no corría ningún
> colector.)*

**Estado de la recogida de datos del Stream** (el recuadro a la derecha, desde el
26/10/2026): una línea por flujo activo con su punto de montaje.
**OK** significa que la última consulta funcionó.  Si no, la línea
indica la causa y desde cuándo: Icecast rechaza el usuario/contraseña
de admin (compruébelos en **Settings → Streams**), no está accesible,
no responde a tiempo, envía una página de estadísticas ilegible o
responde con otro error.  Con la primera consulta correcta tras el
problema la línea vuelve sola a OK - antes del 26/10/2026 un error se
quedaba para siempre y decía siempre «comprobar usuario/contraseña de
admin».  Un flujo sin Admin Password indica que no se recogen
estadísticas para él.

**¿Gráfico vacío?** En orden de probabilidad:

1. El servicio **RASTATIME-PLAYOUT** no está en ejecución (él
   aloja el colector).
2. El **Contraseña administrativa** del flujo en **Settings → Streams** está
   vacío o es incorrecto — busque en `logs/playout.log` una
   advertencia de omisión o un HTTP 401.
3. Está mirando un rango anterior al inicio de la recolección —
   los datos solo se acumulan desde la primera pasada del
   colector.

### Puntos de montaje externos y relés (desde el 2026-12-02)

Muchas emisoras entregan su stream a un proveedor que lo redistribuye a
los oyentes.  El servidor del proveedor recoge el stream una vez (una
conexión aquí) y los oyentes se conectan *allí*, por lo que no aparecían
en este gráfico.  El cuadro **External Mount Points** (puntos de montaje
externos) bajo el gráfico (solo administradores) añade esos puntos de
montaje:

- Una fila por punto de montaje: **Type** (AzuraCast, Icecast o
  Shoutcast), la **Listen address** (dirección de escucha) tal como la
  usan los oyentes, y **Active**.  Una dirección de AzuraCast tiene esta
  forma: `https://radio.example.org/listen/station/mount`; RASTATIME lee
  la API now-playing pública de la estación, una consulta para todos sus
  puntos de montaje.  Icecast se lee de `status-json.xsl`, Shoutcast de
  `statistics?json=1`.  No se necesita ni se guarda ninguna contraseña.
- Cada dos minutos, junto con los streams propios de la emisora, cada
  punto de montaje activo pasa a ser una línea propia en el gráfico, con
  el nombre del servidor y del punto de montaje (p. ej.
  `radio.example.org/live`).  Con más de un punto de montaje, el gráfico
  muestra además una línea **Total**, la suma de todos los puntos de
  montaje.
- **Not counted on the local mount points (user agent contains)** (no
  contados en los puntos de montaje locales): las conexiones de relé del
  proveedor en los puntos de montaje propios contarían si no dos veces,
  aquí y como oyentes del proveedor.  Las conexiones cuyo agente de
  usuario contiene uno de estos textos se dejan fuera (uno por línea,
  mayúsculas y minúsculas dan igual; sugerido: `Liquidsoap`).  Los
  equipos de monitorización que mantienen una conexión abierta pueden
  dejarse fuera del mismo modo.  `logs/playout-stdout.log` indica en cada
  cambio lo que se deja fuera (`listener stats: /mount - 2 connection(s)
  not counted (...)`).
- El cuadro de estado recibe una línea por punto de montaje externo
  activo: **OK**, o desde cuándo el servidor no está accesible, no
  responde a tiempo, no envía estadísticas legibles o ya no incluye el
  punto de montaje.
- Show Listener Stats suma también los puntos de montaje externos.  Las
  cifras anteriores al 2026-12-02 contienen los relés y no los oyentes
  del proveedor; por eso compare solo a partir de esa fecha.

**Save** (guardar) se aplica desde la próxima consulta, en menos de dos
minutos.

---

## 4. Show Listener Stats

**Analytics → Show Listener Stats** pliega los mismos datos de
audiencia **por episodio**: para cada programa del
rango elegido obtiene el número **medio** y el **máximo** de
oyentes simultáneos durante su emisión.

Esta es la página para decisiones de programación — compare las
cifras de un programa a lo largo de semanas, o dos programas en la
misma franja.

> **Las cifras de programa necesitan datos de programa.** Un
> programa emitido antes del inicio de la recolección (o con el
> playout detenido) muestra ceros — la agregación solo puede
> plegar los puntos de datos que existan en `cc_listener_count`
> para la ventana horaria del programa.

## 5. Minutos de programa (desde 2026-11-03)

Las cifras del informe anual a las autoridades están en dos páginas,
cada una con un selector de año (hora de la emisora; el año en curso
hasta hoy): **Analytics → Programme Minutes** (Minutos de programa, esta
sección) y **Analytics → People Involved** (Participantes, § 6).  Hasta
el 2026-11-04 ambas eran una sola página, el «Yearly Report» (informe
anual).

Marque **Own production** (producción propia) en un programa (Edit Show
→ What; el icono de ayuda junto a la casilla la explica en breve; único
o recurrente; las plantillas y el Import/Export lo llevan como
`own_production`).  La página cuenta los
episodios de los programas marcados emitidos en el año - terminados, no
borrados, sin retransmisión antigua - con su duración **programada**,
redondeada a minutos por programa y mes.  Los programas cuyo
**tipo de programa** está marcado *Cuenta como repetición* (Ajustes →
[Tipos de programa](./SETTINGS.md), desde el 2026-11-16; antes,
los configurados como [Repetición de otro programa](./CALENDAR.md))
tienen su propia columna (primeras emisiones frente a repeticiones),
porque la mayoría de las autoridades los declaran por separado.  Los programas sin la casilla
aparecen en gris con sus minutos bajo «otros programas (no contados)»
para ver qué queda fuera.  Una tabla por mes y **Download CSV (minutes)**
(por programa con género y categoría, totales, por mes) completan la
sección.

**Por tipo de programa, género y categoría** (desde el 2026-11-10; tipo
de programa desde el 2026-11-16, por defecto; *Group by* ofrece también
**Show type**): debajo de los meses,
los mismos minutos agrupados por **Género**, **Categoría** o **Género y
categoría** de los programas (a elegir en *Agrupar por*), con las
columnas episodios de producciones propias, minutos de producciones
propias como primeras emisiones y como repeticiones, minutos de otros
programas y total.  Los valores se agrupan sin distinguir mayúsculas /
minúsculas ni espacios alrededor y se muestran con su grafía más usada;
los programas sin valor forman la fila *Sin género* / *Sin categoría*.
**Descargar CSV** exporta la agrupación elegida.  Los minutos se
redondean por grupo, así que una suma puede diferir en uno o dos minutos
de los totales por programa.  La categoría se fija en el programa (Edit
Show → What, texto libre con sugerencias; migración de base de datos
0082).

**Por nombre del presentador** (desde el 2026-11-24): *Agrupar por* →
**Nombre del presentador** (*Host name*) muestra los mismos minutos por
persona introducida en Edit Show → What → *Host names* (véase el capítulo
Calendario).  Un programa con varios presentadores cuenta por completo
para cada uno - la fila de una persona responde a «cuántos minutos
presentó esta persona» -, por eso las filas suman más que el total; la
fila *Total* cuenta cada programa una vez.  Un programa cuenta solo con
sus propios nombres: un programa de repetición sin nombres propios aparece
en la fila *Sin nombres*, como cualquier otro programa sin nombres.

Program Managers y Admins abren esta página.

## 6. Participantes (desde 2026-11-03)

**Analytics → People Involved** (Participantes) cuenta las personas que
hicieron las **producciones propias** de la emisora en un año.  Desde el
2026-11-07: **People involved** (participantes) = los **Hosts
involved** (presentadores; Edit Show → What, debajo de **Own
production**; el campo aparece en cuanto se marca la casilla), contados
**una vez al año**, + los **Guests involved** (invitados) de cada
episodio emitido (Extras → People Involved, «Participantes», en el
calendario), contados **por episodio**.  Solo cuentan los programas con
**Own production**: un programa sin la casilla conserva su número, pero
queda fuera hasta que se vuelva a marcar; los programas cuyo tipo cuenta
como repetición (desde el 2026-11-16; antes *Repeat of*) aparecen en la
lista, pero no cuentan nada.
**Only shows without a value** (solo programas sin valor) y **Download
CSV** (descargar CSV) ayudan con el informe anual.  Desde el 2026-11-24 los programas pueden llevar los **Host names** (nombres de los presentadores; Edit Show → What): una persona con nombre cuenta una vez, sin importar cuántos programas presente; **Host Names** en la página los muestra, les cambia el nombre y los combina.  Los detalles están
en [Archivo](./ARCHIVING.md) § 6.

Program Managers y Admins abren esta página.

## 7. Música por país (desde 2026-11-08)

**Analytics → Music by Country** (Música por país) muestra de dónde
viene la música que salió al aire en un año: la cuota musical de la
emisora.  Un año cada vez (hora de la emisora; el año en curso hasta
hoy).

Se cuentan las emisiones de la Playout History (§ 1) de las pistas cuyo
tipo tiene el código `music` (Settings → Track Types); las pistas de
otro tipo o sin tipo no cuentan.  Cada emisión cuenta con el país de su
pista tal como está hoy (Edit Track → **País**, leído de la etiqueta
`Country` al importar; véase [Biblioteca](./LIBRARY.md)), así que
corregir un país corrige también las emisiones pasadas.  Una pista sin
país cuenta como **Sin país**; una combinación como
`Germany/Switzerland` es una fila propia.

La página muestra los minutos de música, las emisiones, el número de
países y la proporción de minutos con país; una tabla por país
(emisiones y minutos con sus proporciones, ordenada por minutos, *Sin
país* al final); una tabla por mes (emisiones, minutos, minutos con
país y su proporción); y las **25 pistas de música más emitidas sin
país**: introduzca su país para completar el informe.  **Descargar
CSV** añade una tabla de los minutos por país y mes.

No se cuentan, porque no están en la Playout History: la música que los
DJ tocan en directo, las entradas de línea y los webstreams, ni las
emisiones de pistas borradas desde entonces.  El historial empieza con
la primera emisión registrada de la instalación; la página lo indica si
empieza más tarde en el año.

Program Managers y Admins abren esta página.

## 8. Escucha diferida (desde 2026-12-10)

**Analytics → Listen Again** (escucha diferida) muestra cuántas veces se
reprodujeron los episodios en el reproductor de escucha diferida
RASTAREWIND (véase [Grabación 24/7, sección 6.6](./RECORD_PER_HOUR.md#66-exportación-para-escuchar-más-tarde-a-rastarewind-desde-2026-12-06)).
RASTAREWIND cuenta las reproducciones a partir del registro de su
servidor web y deja los totales en un archivo de su servidor; la
exportación recoge ese archivo una vez por hora, en la sesión que abre
de todos modos.  La entrada de menú aparece en cuanto se marca
**Statistics** → *Fetch the listening figures* en Settings → Local
Machine → Catch-up Export (hace falta la migración de base de datos
0094).

Elija el **Periodo**: los últimos 7, 30, 90 o 365 días o todos los
días, hasta el día más reciente con cifras.  La página muestra:

- las reproducciones, las horas entregadas, la proporción de
  reproducciones en móviles y tabletas, los oyentes por día de media y
  en el día de más actividad;
- un gráfico de reproducciones (barras) y horas entregadas (línea) por
  día;
- los programas ordenados por reproducciones, con los episodios
  escuchados; un programa eliminado después aparece como «Programa n.º
  id (eliminado)»;
- los 20 episodios más escuchados, con el inicio de la emisión y el
  número de días con reproducciones;
- cuántos días después de la emisión se produjeron las reproducciones
  (el mismo día, 1-6 días después, 7 días o más);
- las reproducciones por hora del día, sobre los días del último
  archivo recogido (30 días), sea cual sea el periodo elegido;
- una tabla por día: reproducciones, horas, reproducciones en móviles y
  tabletas, oyentes, visitantes.

Qué significan las cifras:

- Una **reproducción** es lo que un dispositivo obtiene de un episodio
  sin una pausa larga, en cuanto suma unos segundos de audio;
  RASTAREWIND fija las reglas exactas.  Saltar dentro de un episodio no
  es una nueva reproducción.
- Las **horas entregadas** son audio enviado a los oyentes: un límite
  superior de lo que se escuchó, porque los navegadores cargan por
  adelantado.
- Los **oyentes** son los dispositivos con al menos una reproducción en
  un día; los **visitantes**, los dispositivos cuyo reproductor obtuvo
  la programación ese día.  Un dispositivo es una dirección con un
  navegador: dos personas tras una misma dirección con el mismo
  navegador cuentan una vez, una persona con móvil y ordenador, dos.
  Quien escucha cinco días está en cinco cifras diarias; por eso los
  oyentes nunca se suman entre días: la página muestra en su lugar la
  media por día y el día de más actividad.
- Los días son días naturales de la emisora.  Una reproducción se
  cuenta cuando ha terminado, así que las cifras de hoy y de ayer aún
  pueden crecer.
- El archivo abarca los últimos 30 días; RASTATIME conserva los días
  más antiguos, de modo que el historial supera los 30 días a partir de
  la primera recogida.  Antes del primer día contado no hay cifras, lo
  que no es lo mismo que cero.
- La página indica cuándo RASTAREWIND elaboró las cifras y cuándo se
  recogieron.  Si una recogida falla (no hay archivo en el servidor,
  porque RASTAREWIND solo lo escribe mientras cuenta, o un archivo que
  RASTATIME no entiende), lo indica en naranja y conserva las cifras que
  tiene.
- El archivo solo contiene totales y los números de programas y
  episodios: ni direcciones, ni dispositivos, ni nombres.

Hosts, Program Managers y Admins abren esta página, como Listener Stats.
