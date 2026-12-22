# Máquina local

> **Dónde está usted en el manual.** Este capítulo cubre
> la página Configuración → **Máquina local**, que posee
> cada aspecto vinculado a la *máquina del operador
> misma* — salida de tarjeta de sonido, dispositivos de
> entrada line-in, formato de importación y carpeta de
> importación local. Para los
> streams salientes del lado de red, vea
> [Streams](./STREAMS.md). Para el tipo de item de
> biblioteca que *referencia* una entrada de tarjeta de
> sonido, vea [Line-In](./LINE_IN.md).

La página **Máquina local** es donde informa a RASTATIME
sobre los recursos físicos en la máquina del operador:
qué salida de altavoz reproducir, qué dispositivos cuentan
como candidatos line-in, en qué formato entran los archivos
sin pérdida en la biblioteca, y qué carpeta el analyzer debe
vigilar para pistas importadas.

La página reemplaza la página "Soundcard" del LibreTime
original y añade la función carpeta de importación. La URL
legacy todavía funciona; solo el título de la página y el
slug cambian.

---

## 1. La página

Configuración → **Máquina local**.

**Un solo guardado para la página** *(desde 2026-10-27)*: el botón
**Save** arriba a la derecha y el mismo abajo guardan cada sección
que haya cambiado - tarjeta de sonido, formato de importación,
carpeta de importación (con la casilla de la importación masiva),
importación FTP, grabación 24/7, exportación para escuchar más tarde
y grabación de programas - una tras otra; las secciones sin cambios
no se vuelven a guardar.  Cada sección muestra su resultado en su
propia línea, un resumen aparece junto al botón.  Los botones que
actúan al instante - Apply now, Scan Now, Fetch now, Check, Move
library, Create key pair - siguen en sus secciones.

Secciones independientes: Tarjeta de sonido (salida +
entrada), Formato de importación, Carpeta de importación local,
y después importación FTP, ubicación de la biblioteca de medios y
carpetas de grabación.

---

## 2. Tarjeta de sonido — Dispositivos de salida

La lista muestra cada dispositivo de salida de audio que
la máquina del operador expone.

### Salida por defecto (el "monitor")

El dispositivo seleccionado es la salida **monitor /
cue**:

- El botón **Escuchar** del Panel reproduce sobre él.
- El botón **Vista previa** de la Biblioteca reproduce
  sobre él.
- La vista previa del show-builder también reproduce
  sobre él.

> **Lo que NO es.** La salida por defecto *no* es el
> stream público. Los oyentes no oyen lo que se reproduce
> aquí.

### Por qué elegir un dispositivo específico

- **Emisoras de operador único** con un solo conjunto de
  altavoces — deje por defecto.
- **Emisoras de dos monitores** con un altavoz "air-check"
  y un altavoz "interno" — elija aquí el altavoz interno.
- **Emisoras solo-auriculares** — elija el dispositivo de
  auriculares.

### Pseudo-dispositivo "(Por defecto del sistema)"

La primera entrada es siempre **(Por defecto del
sistema)**. Esto sigue lo que el sistema Windows / Linux
ha marcado como salida de audio por defecto.

> **Cómo funciona bajo el capó.** Los dispositivos se
> enumeran vía `audio.soundcard.windows_manager` (WASAPI
> en Windows, portaudio en Linux). El dispositivo
> seleccionado se persiste en `cc_pref` como
> `default_output_device_id`. Vea ARCHITECTURE §9.

### «Off - stream only» (desde el 2026-11-02)

La lista **Main Output** tiene una entrada permanente **Off - stream
only (no local monitor output)**. Elíjala en una máquina sin
dispositivo de audio utilizable - máquina virtual, servidor sin tarjeta
de sonido, un estudio que monitorea el stream Icecast en su lugar: el
motor de playout no renderiza entonces ninguna salida local. Por qué
importa: un vaciado del búfer de una salida local puede detener todo el
motor, streams incluidos (visto dos veces en una tarjeta de sonido
virtual durante el ensayo de instalación). Aplíquelo como cualquier
otro cambio de Main Output («Aplicar ahora» abajo); la línea de estado
muestra entonces **off (stream only)**.

### Aplicar un cambio — «Aplicar ahora»

> **Desde el 16/09/2026 esto ocurre por sí solo.** Tras guardar, la
> reproducción detecta el dispositivo cambiado en su siguiente
> actualización de la programación (en menos de dos minutos) y reinicia
> la cadena de audio en el siguiente momento tranquilo, o, con una
> programación 24/7, entre dos pistas de archivo. Los oyentes siguen
> conectados a través de los montajes de reserva. Lo mismo vale para la
> grabación 24/7, las duraciones de crossfade (pistas y programas) y las
> salidas de emisión.
> **Aplicar ahora** sigue siendo la forma de forzarlo de inmediato.

Guardar almacena el dispositivo; **todavía no** mueve el
monitor local. El motor de emisión compila el dispositivo
elegido en su script de Liquidsoap al arrancar el servicio, y
Liquidsoap lee ese script solo en su *propio* arranque.
Aplicar un cambio requiere por tanto reiniciar ambos
servicios, en ese orden.

En lugar de reiniciar en silencio al guardar — lo que cortaría
la emisión pública sin avisar — la página ofrece un botón
deliberado bajo el selector:

**Aplicar ahora (reinicia la cadena de audio)** — reinicia
RASTATIME-PLAYOUT (que regenera el script con el nuevo
dispositivo) y después RASTATIME-LIQUIDSOAP (que lo carga).

Encima del botón, la página indica **qué salida está impulsando
realmente el monitor**, leída del script de Liquidsoap generado y no
del ajuste guardado. Si ambos difieren — el cambio aún no se ha
aplicado, o el dispositivo no pudo abrirse — la línea lo señala en
ámbar. Un valor guardado no prueba que esté en uso.


> **Impacto en antena.** El segundo reinicio corta las
> conexiones de fuente de Icecast durante unos segundos; los
> oyentes perciben un breve silencio. Hágalo entre programas.
> El botón pide confirmación.

> **Cómo se identifica el dispositivo.** PortAudio enumera el
> mismo punto final una vez por API anfitriona de Windows (MME,
> DirectSound, WASAPI, WDM-KS), y cuál de esas copias funciona
> realmente depende del dispositivo. Por eso RASTATIME prueba los
> candidatos al arrancar — mediante la API **bloqueante** de
> PortAudio, la que usa el propio Liquidsoap — y toma el primero
> que se abre de verdad. Medido a 44,1 kHz en la máquina del
> estudio: MME y DirectSound funcionan con unos auriculares USB;
> WASAPI funciona cuando el formato de Windows del punto final
> coincide (véase la nota siguiente), y WDM-KS no admite la API
> bloqueante en absoluto. Si ningún candidato se
> abre, RASTATIME mantiene el punto final por defecto del sistema
> y registra cada motivo de fallo en el registro de emisión.

> **El dispositivo se escribe en el script por su nombre, no por
> su número.** PortAudio numera sus dispositivos en el orden de
> enumeración, y en una máquina donde los puntos finales aparecen
> tarde tras un reinicio o van y vienen (auriculares USB, audio
> HDMI), esos números se desplazan. Desde el 2026-09-05 el script
> nombra por tanto el punto final (`device_name="…"`); Liquidsoap
> busca el nombre cuando *él* arranca, de modo que un número que
> cambió entre los dos arranques de servicio ya no puede enviar el
> monitor a la toma equivocada. El nombre solo se usa cuando la
> entrada que selecciona se sabe que reproduce (MME o WASAPI,
> abierta en la misma prueba de arriba); si no, RASTATIME vuelve al
> número y lo explica en el registro de emisión. La línea «activo»
> de arriba muestra cuál está en uso.

> **El formato de Windows del dispositivo debe ser 44,1 kHz.**
> Liquidsoap funciona a 44,1 kHz, y WASAPI en modo compartido exige
> exactamente la frecuencia de mezcla configurada del punto final. Un
> dispositivo cuyo formato predeterminado de Windows está en 48 kHz es
> rechazado por todas las API anfitrionas y parece muerto — medido en
> el Tascam US-16x08, inutilizable hasta que su formato se puso en
> 44,1 kHz (Configuración de sonido → la salida → Avanzado → formato
> predeterminado). El registro de emisión señala esta corrección al
> ver una frecuencia rechazada. Una reinstalación del controlador puede
> restablecer el formato; la línea «activa» de arriba muestra entonces
> la discrepancia. Salida y captura Line-In en la misma interfaz
> funcionan a la vez.

### Reinicios automáticos y avisos de salud

Dos situaciones reinician el motor de audio sin el botón, y tres
avisos del panel lo vigilan (desde el 2026-09-05; la salvaguarda y
el tercer aviso desde el 2026-09-07):

- **Tras un reinicio de la máquina.** Ambos servicios arrancan en
  paralelo, y el motor puede cargar el script anterior antes de que
  la emisión haya generado el nuevo. Si la emisión detecta que su
  generación cambió el script en los primeros diez minutos tras el
  arranque, reinicia ella misma RASTATIME-LIQUIDSOAP. Tan pronto no
  hay nada en antena. Los cambios posteriores siguen necesitando el
  botón o el orden manual: primero la emisión, luego Liquidsoap.
- **Reinicio planificado.** La versión de Windows de Liquidsoap
  pierde memoria lentamente mientras funciona, así que la emisión lo
  reinicia a propósito. Cuándo: dentro de una ventana que se abre a
  las 04:00 (ajuste de máquina `RASTATIME_LIQUIDSOAP_NIGHTLY_RESTART`,
  `HH:MM` u `off`) en cuanto el motor tiene más de N días
  (`RASTATIME_LIQUIDSOAP_RESTART_EVERY_DAYS`, 1 por defecto, `0` =
  desactivado) u ocupa más de `RASTATIME_LIQUIDSOAP_RESTART_AT_MB`
  (1536 por defecto); y a cualquier hora por encima de
  `RASTATIME_LIQUIDSOAP_RESTART_HARD_MB` (3072 por defecto). Cómo
  (desde el 2026-09-09): en un momento tranquilo sin nada en antena o,
  con programa 24/7, entre dos pistas de la lista en curso, de modo
  que el hueco de unos dos segundos sustituye a un fundido en lugar de
  cortar una pista. Un webstream o line-in a cualquiera de los lados
  del límite hace esperar al siguiente. Desde el 2026-10-02 la pista que
  sigue al reinicio entra en su audio los pocos segundos que duró el
  reinicio, para que el programa conserve sus horarios en lugar de
  terminar con ese retraso. Desde el 2026-11-30 el reinicio espera
  mientras un DJ está conectado a la fuente master o de programa,
  también cuando la parrilla sigue bajo el DJ o no hay nada más en
  antena, porque un reinicio desconectaría al DJ; sigue en cuanto el
  DJ se ha desconectado. Y si el motor antiguo tarda en detenerse más
  de lo que espera la orden de reinicio del gestor de servicios (el
  2026-11-28 la parada duró tres segundos y la emisora estuvo en
  silencio 47 segundos), la emisión espera a que termine la parada y
  arranca el motor ella misma: tras unos segundos en lugar de más de
  medio minuto. Desde el 2026-09-09 las
  fuentes DJ comunican ellas mismas sus conexiones y desconexiones,
  así que la emisión ya no consulta al motor cada cinco segundos; esa
  consulta era la causa principal del crecimiento. Si la memoria se
  mantiene estable durante una semana,
  `RASTATIME_LIQUIDSOAP_RESTART_EVERY_DAYS` puede subirse (7 a 30).
  Tenga en cuenta también el límite blando de memoria: con Stereo Tool
  activo el motor ya arranca en unos 1000 MB, y un día completo de
  música añade de 16 a 19 MB por hora (alrededor de medio megabyte por
  pista reproducida). El valor predeterminado de 1536 MB se alcanza así
  tras unas 30 horas y el disparador de memoria reinicia el motor cada
  dos noches, diga lo que diga el intervalo. Suba
  `RASTATIME_LIQUIDSOAP_RESTART_AT_MB` para dejar margen por encima de
  esa base (2560 MB en una máquina con 16 GB de RAM); el límite duro de
  3072 MB sigue protegiendo la máquina. Suba también el aviso del panel
  `RASTATIME_LIQUIDSOAP_MEMORY_WARN_MB` (2816 MB, entre ambos límites);
  si no, el banner aparece el último día antes de cada reinicio
  planificado.
- **Respaldo standby para los oyentes.** Un segundo Liquidsoap
  diminuto (servicio RASTATIME-STANDBY, script `standby.liq` generado
  por la emisión con los mismos codificadores) emite silencio en una
  copia `-standby` de cada punto de montaje público, e `icecast.xml`
  señala esa copia como respaldo de cada punto público. Durante los
  dos segundos de un reinicio Icecast traslada a los oyentes al punto
  standby y los devuelve; nadie se desconecta. Instálelo una vez como
  administrador con `backend/playout/config/nssm-install-standby.ps1`
  después de que la emisión haya generado `standby.liq`, y reinicie
  Icecast una vez para que lea los puntos de respaldo. Ajuste
  `RASTATIME_STANDBY_AUDIO` a un archivo de audio si prefiere una cama
  sonora de emisora en lugar de silencio. Si renombra o añade una salida
  de flujo, el lado standby la sigue por sí solo (reinicie
  RASTATIME-STANDBY cuando el registro de la emisión lo pida), pero los
  bloques de respaldo de Icecast no: añada un bloque correspondiente
  para el nuevo punto de montaje en `icecast.xml` y reinicie Icecast. La
  emisión avisa en su registro, en cada arranque, de los puntos públicos
  sin respaldo.
- **Por nombre o nada.** Justo antes de cada reinicio automático la
  emisión vuelve a leer la lista de tarjetas de sonido y direcciona
  el Main Output por el *nombre* del dispositivo. Si en ese momento
  no es posible (la pantalla del estudio duerme y su punto final
  HD-Audio ha desaparecido, el dispositivo fue renombrado, o solo
  coincide una entrada DirectSound/WDM-KS), el reinicio automático
  se omite y el motor en marcha sigue reproduciendo; el registro de
  la emisión indica el motivo. Reinicie manualmente cuando el
  dispositivo vuelva. Antecedente: el 2026-09-06 y el 2026-09-07 el
  reinicio de las 04:01 usó un índice de dispositivo tomado con la
  pantalla dormida; el motor nuevo abrió el punto final equivocado,
  murió a los dos segundos y fue reiniciado en bucle hasta la mañana.
- **Aviso de memoria.** El banner del panel muestra *Liquidsoap usa
  N MB* cuando la memoria del motor supera 2048 MB (ajuste de
  máquina `RASTATIME_LIQUIDSOAP_MEMORY_WARN_MB`). Reinicie la
  emisión y después Liquidsoap en un momento tranquilo. Desde el 15/09/2026 el registro de la emisión anota además cada
  15 minutos la memoria del motor con su crecimiento desde el
  arranque; busque `Liquidsoap memory` en `playout-stdout.log` para
  ver la tendencia.
- **Aviso de Main Output.** El banner muestra *Main Output:
  Liquidsoap reproduce en … en lugar de …* cuando el motor no
  mantiene ninguna sesión de audio en el dispositivo de salida
  elegido aunque lleve un rato funcionando. El monitor está entonces
  en la toma equivocada; reinicie la emisión y después Liquidsoap.
- **El Main Output permanece abierto.** Desde el 14/09/2026 el motor
  abre el Main Output una sola vez al arrancar y ya no lo cierra
  mientras funciona. El pequeño búfer delante del dispositivo se
  vaciaba antes unas dos veces al día; el motor volvía a abrir entonces
  el dispositivo con una lista de dispositivos desactualizada y se
  detenía o reproducía en otro dispositivo. Ahora un breve silencio
  cubre ese momento y el búfer ajusta la velocidad de reproducción de
  forma inaudible para mantenerse lleno. Si alguna vez sospecha de ese
  ajuste, ponga la configuración de la máquina
  `RASTATIME_LIQUIDSOAP_LOCAL_OUTPUT_ADAPTIVE` en `false` y reinicie
  la emisión y después Liquidsoap; la salida sigue abierta con un
  búfer fijo.
- **Búfer del dispositivo.** Desde el 27/11/2026 el motor da al Main
  Output un búfer de dispositivo de un segundo. Cuando el motor está
  ocupado durante una fracción de segundo, la tarjeta de sonido sigue
  reproduciendo desde este búfer; con el búfer anterior, mucho más
  pequeño, un momento así detenía el motor, y los streams, la grabación
  y el Main Output se interrumpían de 10 a 15 segundos. Por ello el
  Main Output suena aproximadamente un segundo más tarde que antes. La
  configuración de la máquina `RASTATIME_LIQUIDSOAP_LOCAL_OUTPUT_LATENCY`
  cambia el valor en segundos (0,05 a 5); `default` restablece el
  pequeño búfer propio de PortAudio. Reinicie después la emisión; ella
  misma reinicia Liquidsoap.
- **Aviso de motor parado.** El banner muestra *Liquidsoap no está
  en marcha* o *Liquidsoap se reinicia sin parar (bucle de fallos)*
  cuando no existe ningún proceso del motor o aparece uno nuevo en
  cada exploración. Lea la rebanada más reciente
  `logs/liquidsoap-stdout-*.log` (normalmente el dispositivo
  Main Output), corrija la causa y reinicie la emisión y después
  Liquidsoap.

---

## 3. Tarjeta de sonido — Dispositivos de entrada

> **Nota (2026-10-20):** la lista de dispositivos de entrada ya no está en
> esta página. El dispositivo de captura de un Line-In se elige en la propia
> entrada Line-In (Biblioteca → Line-In → crear o editar, véase
> [LINE_IN.md](./LINE_IN.md)). El resto de esta sección describe la antigua
> lista a título orientativo.

La lista muestra cada dispositivo de entrada de audio. La
casilla de verificación controla cuáles son **candidatos**
para uso como Line-Ins nombrados.

### Cuáles habilitar

| Dispositivo | ¿Marcar? | Por qué |
|---|---|---|
| **Micrófono de estudio** | Sí | La razón por la que la mayoría de las emisoras tienen un line-in. |
| **Salida de mezclador** | Sí | El mix de estudio completo como fuente única. |
| **Micrófono incorporado** | Solo si se usa | Desmarcar lo suprime del menú desplegable de creación Line-In. |
| **Micrófono de webcam** | No (normalmente) | Baja calidad, a menudo seleccionado por accidente. |
| **Jack line-in trasero** (si no se usa) | No | Misma prevención de accidente. |

Marcar / desmarcar **no desactiva** el dispositivo a nivel
OS — Windows lo sigue viendo.

### Del dispositivo de entrada al Line-In nombrado

Para usar un dispositivo como fuente de planificación, cree
un Line-In nombrado en la biblioteca bajo **Line Inputs → +
Nuevo** — desde el 17/09/2026 ese diálogo es el único editor
completo (nombre, dispositivo, canales); la
antigua sección Line-In Sources de esta página ya no existe.
Vea [Line-In](./LINE_IN.md).

---

## 4. Salida por defecto para cue / monitor

El menú desplegable bajo la lista de dispositivos de
salida re-expone el por defecto en forma de fila única.

---

## 5. Formato de importación

*(Desde el 2026-10-14.)*  Una casilla: **Convertir el audio sin
pérdida (WAV, FLAC, ...) a MP3 de 320 kbps al importar** —
**activada** por defecto.  Se aplica a todas las vías por las que una
pista entra en la biblioteca: subida del navegador, carpeta de
importación local, importación FTP y el comando de importación masiva.
Pulse **Save** (arriba a la derecha o abajo); la siguiente importación
sigue el nuevo valor, no hace falta reiniciar nada.

Lo que hace la importación con cada archivo:

| Audio dentro del archivo | Qué ocurre |
|---|---|
| MP3, MP2, MP1, AAC en M4A / MP4, OGG Vorbis, Opus | Se importa tal cual — nunca se recodifica. |
| AAC en bruto (`.aac`) | Siempre se reempaqueta en un `.m4a`, **sin** recodificar, esté la casilla activada o no. Un archivo AAC en bruto no tiene índice, así que su duración solo puede estimarse (unos 2 s de más en los archivos comprobados), y no puede llevar etiquetas. |
| Windows Media Audio (`.wma`, con o sin pérdida) *(desde 2026-10-21)* | Siempre se convierte a MP3 de 320 kbit/s, esté la casilla activada o no; los navegadores no reproducen WMA y sería el único formato sin normalizar de la biblioteca.  El original no se conserva. |
| Sin pérdida: WAV, FLAC, AU, Apple Lossless (ALAC) en M4A | Casilla **activada**: se convierte a MP3 de 320 kbps antes de entrar en la biblioteca; el original sin pérdida **no se conserva**.  Casilla **desactivada**: se importa tal cual. |

- **Cuenta el audio, no la extensión.**  Un `.m4a` con Apple Lossless
  se convierte; un `.wav` con datos MP3 no.
- **Etiquetas y carátula se conservan.**  Título, artista, álbum,
  género, año, número de pista, compositor, copyright, sello, ISRC,
  BPM, idioma, comentario, las fechas **Expiry** y **Enable**, el
  **país** y el **Media Type** se escriben en el MP3,
  y una carátula JPEG o PNG incrustada se mantiene.  El archivo
  conserva su nombre con la nueva extensión (`Interview.wav` pasa a
  ser `Interview.mp3`); un archivo sin etiqueta de título muestra ese
  nuevo nombre como título, como cualquier subida sin etiquetas.
- **Frecuencia de muestreo y canales.**  32, 44,1 y 48 kHz se quedan
  como están; las demás frecuencias (por ejemplo 96 kHz) pasan a
  44,1 kHz.  Más de dos canales se mezclan a estéreo.
- **Medido tras la conversión.**  Duración, puntos de cue, ReplayGain
  y sonoridad se toman del archivo que acaba en la biblioteca.
- **Una conversión fallida nunca cuesta la importación**: entonces se
  importa el archivo original sin cambios.
- La conversión se ejecuta con prioridad baja, para que un lote grande
  no quite potencia de cálculo al playout; una pista convertida
  simplemente aparece un poco más tarde en la biblioteca.
- **Los episodios de podcast no se convierten** — se descargan
  directamente en la biblioteca sin pasar por el análisis de
  importación.

> **Por qué funciona así.**  Los streams tienen pérdida de todos
> modos, y un FLAC o un WAV ocupa entre tres y cuatro veces y media el
> espacio de un MP3 de 320 kbps.  El resto de la biblioteca es MP3, y
> el MP3 lleva la fecha **Expiry** de forma fiable; en un M4A muchas
> herramientas la pierden.  El audio con pérdida (MP3, AAC, Ogg
> Vorbis, Opus) no se toca, porque recodificar un formato con pérdida en
> otro solo cuesta calidad.  Vea ARCHITECTURE §23.57.

> **Pistas importadas antes del 2026-10-14.**  Los archivos sin
> pérdida que ya estaban en la biblioteca los convierte una vez un
> técnico con el comando `convert_lossless` (primero una prueba en
> seco; una pista en antena o programada en las próximas seis horas
> se omite, y no se convierte nada mientras la biblioteca de medios se
> traslada).  La pista conserva su id, su lugar en playlists y
> programas y su Cue In; la sonoridad se mide de nuevo en el MP3.

> **Bajo el capó.**  El ajuste es la clave `cc_pref`
> `convert_lossless_to_mp3` (ausente = activada).  La aplicación web
> la envía con cada mensaje de importación al analyzer
> (`options.convert_lossless`); su paso `convert_format` se ejecuta
> justo después de leer las etiquetas.  Una pista convertida guarda el
> md5 de su original en `cc_files.source_md5`, para que la importación
> masiva siga reconociendo el mismo WAV o FLAC como ya importado.  Solo
> la importación masiva comprueba el md5; la página de subida y la
> carpeta de importación nunca lo hicieron.  Desde 2026-10-16,
> `bulk_import --allow-duplicates` importa ese archivo de todos modos
> (mismo audio, etiquetas distintas) en lugar de omitirlo.  Desde el
> 21/11/2026, `--allowed-extensions` sustituye la lista de tipos de
> archivo (`--allowed-extensions mp3,flac` solo importa MP3 y FLAC); sin
> la opción se importa todo tipo que acepte la subida.

---

## 6. Carpeta de importación local

La Carpeta de importación local es un directorio en la
máquina del operador que el analyzer vigila para nuevos
archivos. Todo lo que se suelta en la carpeta se importa
automáticamente a la biblioteca en el próximo ciclo de
poll del analyzer (por defecto cada 60 s).

**Importación masiva: permitir importar duplicados** (casilla bajo la ruta de la carpeta, desde 2026-10-16,
se guarda con el **Save** de la página desde 2026-10-27).  Es el valor por defecto de la importación
masiva por línea de comandos (`bulk_import`): desactivada, un archivo
cuyo md5 - o el md5 de su original sin pérdida - ya está en la
biblioteca se omite; activada, se importa como segunda pista, por
ejemplo el mismo audio con otras etiquetas.  La página de subida y esta
carpeta de importación nunca comprueban duplicados; la casilla no
cambia nada para ellas.  El modificador `--allow-duplicates` lo activa
para una sola ejecución.

### Configurar la carpeta

| Campo | Notas |
|---|---|
| **Ruta de la carpeta** | Una ruta absoluta en la máquina del operador. Debe existir y ser legible por el servicio RASTATIME-ANALYZER. Por defecto: `C:\rastatime\import\`. Dejar vacío para deshabilitar. |
| **Último escaneo** | Cuándo el analyzer corrió un escaneo por última vez. |

El botón **Escanear ahora** dispara un escaneo inmediato
sin esperar el poll de 60 s.

### Cómo se procesan los archivos

El escáner se ejecuta cada 5 minutos (e inmediatamente con **Scan
Now**).  Para cada archivo situado directamente en la carpeta:

1. **Los archivos no de audio se omiten** y se dejan en su sitio —
   el escáner solo toma archivos de audio (`mp3`, `wav`, `m4a`,
   `mp4`, `flac`, `ogg`, `oga`, `aac`, `opus`, `mp2`, `mp1`, `au`;
   desde el 2026-10-14 exactamente la lista que acepta la subida del
   navegador).  La línea de estado los cuenta como «non-audio files
   left alone».
2. **Los archivos aún sin reposo esperan (desde el 17/09/2026).**
   Un archivo modificado en los últimos 60 segundos puede estar
   todavía escribiéndose (copia lenta, subida FTP); la línea de
   estado lo marca como «still being copied» y una pasada posterior
   lo
   recoge.
   Un archivo cuya fecha de modificación está en el futuro (algunas
   fuentes marcan los archivos con su fecha de emisión y la copia
   conserva esa fecha) se mide desde el momento en que llegó a la
   carpeta (desde el 07/11/2026); antes esperaba hasta esa fecha.  Si
   ese momento no se puede leer, la línea de estado lo marca como
   «with a modification date in the future».
3. Cada archivo de audio en reposo pasa al **circuito estándar de
   subida**: se crea una entrada de biblioteca, el archivo se
   **mueve** (no se copia) a la zona `organize` de la biblioteca, y
   el analizador continúa — lectura de metadatos, conversión según el
   **Formato de importación** (sección 5), comprobación de
   reproducibilidad, lugar definitivo en la biblioteca.  Desde
   entonces se comporta exactamente como un archivo subido por la
   interfaz web.
4. **Si la entrega falla, el archivo se mueve a la subcarpeta
   `_failed`** de la carpeta de importación (desde el 2026-10-14;
   antes se borraba).  Allí conserva su ruta relativa
   (`Album/Song.wav` pasa a ser `_failed/Album/Song.wav`; si ese
   nombre está ocupado, se añade un número: `Song (2).wav`).  El
   escáner nunca mira dentro de `_failed`, así que un archivo roto no
   se reintenta en cada pasada — y un archivo rechazado nunca se
   borra.  Si incluso el traslado falla, el archivo se queda donde
   está y la siguiente pasada lo intenta de nuevo.

La carpeta se vacía por tanto de archivos de audio tras cada pasada —
movidos a la biblioteca si hay éxito, a `_failed` si hay fallo.  Los
archivos no de audio permanecen.  La línea de estado indica cuántos
archivos fueron a `_failed` («2 failed (moved to _failed)»).

### Subcarpetas y lotes grandes (desde 2026-10-08)

Las subcarpetas se **recorren**: cada archivo de audio de la carpeta de
importación y de cualquier subcarpeta se importa, carpeta por carpeta
en orden de ruta; una subcarpeta que los traslados dejan vacía se
elimina.  La subcarpeta `_failed` es la excepción: nunca se recorre ni
se elimina.  La estructura de carpetas no pasa a la biblioteca (que
organiza los archivos por sus metadatos): etiquete los archivos antes
de copiarlos.

Un escaneo tampoco entrega nada mientras **300 o más archivos** sigan
en cola en el analizador (procesa alrededor de un archivo por segundo);
la línea de estado muestra esa cola.  Así la biblioteca no acumula
filas que esperan tanto que la limpieza horaria las marca como
fallidas.

Un escaneo entrega como máximo **300 archivos** y se detiene tras
**20 segundos**; el resto espera a la siguiente pasada (cada 5
minutos o **Scan Now**), y la línea de estado indica cuántos esperan.
Así el escaneo se mantiene dentro del límite de tiempo de PHP - un
escaneo interrumpido a mitad de un traslado dejaba antes medio
archivo.  El analizador procesa después la cola archivo a archivo; en
esta máquina un MP3 de cuatro minutos tarda unos 1.1 s (prueba
con 50 archivos, 2026-10-08): cuente con unas 3.000 pistas por hora de
principio a fin y con unas siete horas para 20.000 pistas.  Coloque la carpeta de
importación en la misma unidad que la mediateca (el traslado es
entonces instantáneo y atómico), ajuste antes *Track Type Upload
Default* (el propietario no tiene ajuste: las importaciones en segundo
plano pertenecen al primer administrador, las de Scan Now a usted), y
copie en lotes de unos miles.

### Propiedad

Con **Scan Now**, los archivos importados pertenecen al operador que
pulsó el botón.  Los archivos recogidos por la pasada en segundo
plano pertenecen a la primera cuenta de administrador.

> **Bajo el capó.**  El escáner es la `LocalImportScanTask` del
> gestor de tareas del frontend PHP legacy: se ejecuta con las
> peticiones web normales, como mucho cada 300 s, y actualiza las
> claves `cc_pref` `local_import_last_run` y
> `local_import_last_status` (la línea de estado de esta página).
> Vea ARCHITECTURE §23.12 y, para la carpeta `_failed` y la lista de
> extensiones común, §23.57.

### Importar desde un servidor FTP

Bajo la carpeta de importación hay una segunda fuente de importación
(desde el 17/09/2026): RASTATIME recoge cada 5 minutos (o
inmediatamente con **Fetch now**) los archivos de audio de un
servidor FTP, FTPS o SFTP y los hace pasar por la carpeta de
importación de arriba — que por tanto debe estar configurada.
Active la casilla, rellene servidor, puerto (vacío = valor por
defecto del protocolo), cuenta y la carpeta remota **absoluta**, y
pulse **Save**.

- **Semántica de buzón.**  Tras una descarga verificada, el archivo
  remoto se borra — la cuenta necesita permiso de borrado.  Si el
  borrado falla, el archivo se importa igualmente y el estado
  avisa, porque el siguiente ciclo traería un duplicado.
- **Las subidas en curso son seguras.**  Un archivo solo se recoge
  cuando su tamaño lleva al menos un minuto sin cambiar entre dos
  comprobaciones, y el tamaño se verifica de nuevo tras la
  descarga.  Hasta entonces el estado lo cuenta como «settling».
- **Los archivos no de audio permanecen en el servidor.**  Solo se
  recogen las extensiones de audio de la carpeta de importación.  Una
  entrada remota llamada `_failed` no se toca.
- **Prefiera FTPS o SFTP** — el FTP en claro transmite la
  contraseña sin cifrar.  La contraseña se guarda en la base de
  datos de ajustes como las demás contraseñas de servicios, para
  que la recogida pueda conectarse sin supervisión; la página no la
  muestra nunca más.
- Cada ciclo inicia descargas nuevas durante un minuto como máximo;
  lo demás lo recoge el ciclo siguiente («left for the next run» en
  el estado).

---

## 7. Ubicación de la biblioteca de medios

Desde el 16/09/2026 la carpeta que contiene la biblioteca de medios
(pistas importadas, carátulas, imágenes de programas) es un ajuste de
esta página y ya no una línea de `rastatime.conf`. El archivo de
configuración solo aporta el valor inicial; en cuanto haya movido la
biblioteca una vez, manda el ajuste.

La sección muestra la **ubicación actual**, de dónde procede ese valor
(el ajuste o el archivo de configuración), el número de archivos y el
tamaño de la biblioteca. Para moverla:

1. Escriba la **nueva ubicación**: una ruta absoluta en un disco local
   de esta máquina, por ejemplo `D:\stor`. La carpeta se crea si hace
   falta. No se admiten rutas de red.
2. Pulse **Comprobar**. RASTATIME confirma que puede escribir allí y
   que el disco tiene espacio libre suficiente (la biblioteca más un
   diez por ciento).
3. Pulse **Mover biblioteca** y confirme. Una barra de progreso sigue
   la copia.

Qué ocurre durante el traslado:

- La emisión, la programación, las grabaciones y el monitor local
  siguen funcionando; nada se emite directamente desde la carpeta de la
  biblioteca, la reproducción usa su caché.
- Las importaciones se pausan: las subidas, el rastreo de la carpeta de
  importación local, las descargas de podcasts y las subidas de imágenes
  se rechazan con un breve mensaje hasta que termina el traslado.
- RASTATIME copia la biblioteca con robocopy, comprueba después que cada
  archivo ha llegado con el tamaño correcto y que cada pista de la base
  de datos se encuentra en el nuevo lugar. Solo entonces cambia el
  ajuste. La aplicación web y la API lo siguen al instante; la
  reproducción, en su siguiente actualización de la programación (en
  menos de dos minutos).
- La **copia anterior permanece en el disco**. Bórrela usted mismo
  cuando esté conforme, y solo su contenido, no la carpeta indicada en
  `rastatime.conf`, porque la aplicación web comprueba al arrancar que
  esa carpeta existe.

Si el servicio RASTATIME-API se reinicia durante una copia, la sección
muestra el traslado como *interrumpido*. Escriba el mismo destino y
mueva de nuevo: la copia continúa donde se detuvo y omite los archivos
ya copiados. **Cancelar traslado** detiene una copia en curso; lo ya
copiado permanece en el destino y un traslado posterior parte de ahí.

Si la ubicación configurada faltara o fuera de solo lectura (un disco
no montado, una carpeta renombrada), el banner del panel muestra
*Media library location … is missing* hasta que vuelva a estar
disponible.

---

## 8. Carpetas de grabación (relacionadas)

Configuración → Máquina local tiene **dos** carpetas de salida
de grabación:

### Show Recording

Donde [Grabación por programa](./RECORD_PER_SHOW.md) escribe un
archivo por programa marcado «grabar». *(Renombrada desde
«Recording Folder» al añadir la grabación 24/7 — 2026-06-06.)*

Por defecto: `C:\rastatime\recordings\`.

**Formato** y **Bitrate (kbps)** *(desde 2026-10-18)*: MP3 (por
defecto) / AAC / OGG Vorbis / Opus, 96–320 kbps (320 por defecto).
El playout aplica un cambio en su próximo momento tranquilo (o en el
siguiente límite de pista); los archivos ya escritos conservan su
formato, los nuevos reciben la extensión correspondiente.

**Nombre de archivo** y **Nombres de meses y días** *(desde
2026-12-17)*: cómo se llaman los archivos de grabación - una
plantilla de bloques como `{YYYY}`, `{MMMM}`, `{hh12}` o `{show}` con
texto libre entre ellos, insertados con los botones bajo el campo,
más el idioma de los nombres de meses y días.  Una vista previa
muestra el resultado para un ejemplo y para el próximo episodio
grabado.  Por defecto: `{YYYY}-{MM}-{DD} {hh}-{mm}-{ss} - {show}`.
Un nombre ya existente recibe ` (2)`: nada se sobrescribe.  Detalles
en [Record-per-Show, sección 3.1](./RECORD_PER_SHOW.md).  La API y el
playout necesitan un reinicio tras la actualización.

**Copiar las grabaciones terminadas a** *(desde 2026-11-14)*: una
segunda carpeta, normalmente en una unidad de red, a la que se copia
una vez cada grabación de programa terminada, unos dos minutos después
del programa: todas en una carpeta, nombre de archivo sin cambios, allí
nunca se borra nada.  Introduzca una ruta de red
(`\\servidor\recurso\carpeta`), no una letra de unidad conectada.
Necesita la tarea de Windows RASTATIME-RecordingCopy con una cuenta que
pueda escribir en la carpeta; la línea bajo el campo muestra su último
informe.  Detalles y comando de registro en
[Record-per-Show, sección 4](./RECORD_PER_SHOW.md).  Vacío = desactivado.

**Eliminar el original después de la copia** *(desde 2026-12-06,
desactivado por defecto)*: elimina una grabación de la carpeta de
grabaciones en cuanto su copia se ha releído y resulta idéntica (suma
de comprobación), como pronto diez minutos después del programa y, con
**Copiar las grabaciones de programas a la biblioteca** activado, solo
cuando ya existe su copia en la biblioteca.  Una grabación que ha
cambiado después de la copia nunca se elimina.  Las grabaciones no
forman parte de la copia de seguridad: con esta opción activada, las
copias son lo único que queda.  Detalles en
[Record-per-Show, sección 4](./RECORD_PER_SHOW.md).

**Inicio de grabación (s)** *(desde 2026-11-13)*: segundos que la
grabación de un programa empieza **y** termina más tarde (positivo) o
más temprano (negativo) que el propio programa, de -60 a 60 con un
decimal; 0 por defecto.  Úselo cuando una fuente llega con retraso a la
mezcla: el Line Input tiene un retardo de captura de unos segundos, así
que con 0 el archivo empieza con el final del programa anterior y le
faltan los últimos segundos del programa.  Inicio y final se desplazan
juntos: la grabación conserva la duración del programa, y dos programas
grabados seguidos se relevan en el mismo instante.  El nombre del
archivo conserva la hora de inicio del programa.  Se guarda con el
**Save** de la página; el playout lee el valor en su próxima
actualización de la parrilla (enseguida tras guardar).  La API y el
playout necesitan un reinicio tras la actualización.

**Copiar las grabaciones de programas a la biblioteca** *(desde
2026-10-19)*: si la casilla está marcada, se importa a la biblioteca
una copia etiquetada de cada grabación de programa terminada (tipo de
pista «Recordings», título `<programa> <fecha hora>`, vinculada al
episodio del programa); el archivo de la carpeta de grabaciones no se
toca.  Detalles en
[Record-per-Show, sección 3.6](./RECORD_PER_SHOW.md).  Se guarda con
el **Save** de la página; el playout necesita un reinicio
tras la actualización, después el interruptor actúa de inmediato.

### 24/7 Recording Folder

Donde la [grabación 24/7](./RECORD_PER_HOUR.md) permanente
escribe un archivo por hora de reloj (más un archivo de marcas
`.cues.json`), independientemente de los programas. La activa,
elige un formato / tasa de bits y fija una ventana de borrado
automático directamente en esta sección. Manténgala
**separada** de la Show Recording Folder para que la limpieza
de retención nunca toque los archivos por programa. La carpeta
se crea al guardar si aún no existe.

**Split every** *(desde 2026-12-17)*: 60 (por defecto), 30, 15 o 10
minutos - cuánto dura un archivo.  Los archivos empiezan según el
reloj (14:00, 14:15, ...) y llevan el nombre de su inicio,
`<YYYY-MM-DD HH-MM>`.  Un cambio se aplica desde la primera hora en
punto al menos diez minutos después de guardar (la línea bajo el
campo indica desde cuándo) y no requiere reinicio.  Los tramos más
cortos llegan antes a la carpeta de copia y a la exportación para
escuchar más tarde tras el final de un programa; con la exportación
activada, acuerde primero una duración inferior a 60 minutos con el
equipo de RASTAREWIND.  Detalles en
[Grabación 24/7, sección 3.1](./RECORD_PER_HOUR.md#31-split-every-desde-2026-12-17).

**Copiar las horas terminadas a** *(desde 2026-12-06)*: una segunda
carpeta, normalmente en una unidad de red, a la que se copia una vez
cada hora terminada (audio y archivo de marcas), unos dos minutos
después de la hora: en su carpeta del día, nombres de archivo sin
cambios, allí nunca se borra nada.  Mismas reglas y misma tarea de
Windows RASTATIME-RecordingCopy que la copia de las grabaciones de
programas descrita arriba.  **Eliminar el original después de la
copia** (desactivado por defecto) elimina una hora de la carpeta 24/7
en cuanto su copia se ha releído y resulta idéntica, como pronto diez
minutos después de la hora.  Detalles en
[Grabación 24/7, sección 6.5](./RECORD_PER_HOUR.md).  Vacío =
desactivado.

### Catch-up Export (RASTAREWIND) *(desde 2026-12-06)*

Justo debajo de la sección 24/7 Recording Folder: envía por SFTP cada
hora terminada de la grabación 24/7 al reproductor de escucha diferida
RASTAREWIND - audio, un archivo meta con tamaño y suma de comprobación,
el archivo de marcas reducido y un extracto de datos con los programas,
los episodios y el registro de emisión.  Campos: servidor SFTP y
puerto, nombre de usuario, carpeta de entrada, huella de la clave de
host, **Ventana (días)** (hoy más de 1 a 60 días completos anteriores,
7 por defecto) y un límite de subida.  **Crear par de claves** crea la
clave SSH en esta máquina y muestra la clave pública para el operador
de RASTAREWIND; la clave privada nunca se muestra.  La exportación se
ejecuta en el servicio RASTATIME-WORKER; la línea bajo **Activar**
muestra su última ejecución.  Bajo **Imágenes**, dos casillas,
desactivadas por defecto, envían además las imágenes de los programas
con el logotipo de la emisora y las carátulas de las pistas emitidas
*(desde 2026-12-10)*.  **Statistics** recoge las cifras de escucha de
RASTAREWIND para Analytics → Listen Again (escucha diferida) *(desde
2026-12-10)*.  **Días por delante** (0-60, 0 = desactivado) transmite
también los episodios previstos, para que el reproductor pueda decir
cuándo vuelve a emitirse un programa *(desde 2026-12-22)*.  Detalles en
[Grabación 24/7, sección 6.6](./RECORD_PER_HOUR.md#66-exportación-para-escuchar-más-tarde-a-rastarewind-desde-2026-12-06).

Ninguna de las dos carpetas es candidata para la Biblioteca —
las grabaciones se guardan como archivos autónomos para
descarga / archivo.

> **Aplique los cambios reiniciando el servicio de playout.**
> Los ajustes del grabador se integran en el script Liquidsoap
> al arrancar; tras un cambio, reinicie **RASTATIME-PLAYOUT**
> (el diálogo Save lo recuerda). Solo los valores 24/7 **Delete
> after (days)** y **Split every** surten efecto sin reinicio.

---

## 9. Preguntas frecuentes

### "Mi micro USB aparece en Windows, pero no en RASTATIME."

Tres cosas a verificar:
1. El micro está **marcado** en la lista Dispositivos de
   entrada en esta página.
2. El servicio `RASTATIME-API` corre.
3. El driver de audio Windows todavía permite acceso a la
   entrada.

### "La Carpeta de importación local no importa nada."

Orden de diagnóstico:
1. La ruta de la carpeta es correcta y existe.
2. El frontend web corre (`RASTATIME-APACHE`) — el escáner se
   ejecuta con las peticiones web, así que **Último escaneo**
   solo avanza mientras la interfaz ve tráfico.  **Scan Now**
   fuerza una pasada.
3. Un archivo modificado en los últimos 60 segundos cuenta como
   «still being copied» — espere un minuto y escanee de nuevo.
   Un archivo con fecha de modificación en el futuro cuenta desde su
   llegada a la carpeta.
4. «N failed (moved to _failed)» en la línea de estado significa
   que la entrega falló y el archivo está ahora en la subcarpeta
   `_failed` (vea la pregunta siguiente).  Pruebe el archivo en otro
   reproductor y busque el motivo en `logs\legacy.log`; el servicio
   `RASTATIME-ANALYZER` debe correr para terminar la importación.

### "¿Qué hago con los archivos de `_failed`?"

Cada archivo que hay allí no pudo entregarse a la biblioteca.  Busque
su nombre en `logs\legacy.log` para ver el motivo, pruébelo en otro
reproductor, repárelo o vuelva a exportarlo si hace falta y muévalo de
nuevo a la carpeta de importación — a cualquier lugar fuera de
`_failed`; la siguiente pasada lo importa.  Borre lo que ya no
necesite: RASTATIME nunca vacía `_failed` por sí mismo.

### "Importé un archivo WAV o FLAC y la biblioteca muestra un MP3."

Es el ajuste **Formato de importación** (sección 5): los archivos sin
pérdida se convierten a MP3 de 320 kbps al importar, y el original sin
pérdida no se conserva.  Para importar archivos sin pérdida tal cual,
desmarque la casilla y pulse **Guardar** *antes* de importarlos.

### "¿Por qué mover y no copiar en la Carpeta de importación local?"

Un workflow basado en copia deja al operador con dos
copias de cada archivo importado y sin propiedad clara.

### "¿Puede la Carpeta de importación local estar en un recurso compartido de red?"

Sí, con dos advertencias: el recurso debe estar montado
en la ruta que RASTATIME ve (ej. `Z:\import\`). Las rutas
UNC no son *confiables* con servicios lanzados por NSSM
en Windows.

### "¿Puedo tener múltiples Carpetas de importación local?"

No. El poller escanea un directorio configurado.

### "¿Cuál es la diferencia entre la Carpeta de importación local y el botón Subir?"

| | Subir | Carpeta de importación local |
|---|---|---|
| Origen | Lado del navegador | Sistema de archivos del lado del servidor |
| Mejor para | Uno o dos archivos | Lotes de muchos archivos |
| Timeout | El navegador puede timeout | Sin timeout |
| Propiedad | Usuario conectado | Propietario por defecto configurado |

### "¿La selección de dispositivo de salida afecta lo que oyen los oyentes?"

No. El dispositivo de salida en esta página es la salida
**monitor / cue**. Los oyentes oyen la salida
[Streams](./STREAMS.md).

---

## A dónde ir después

* [Line-In](./LINE_IN.md) — transformar un dispositivo
  de entrada marcado en un item de biblioteca
  planificable nombrado.
* [Biblioteca](./LIBRARY.md) → §2 — alternativas a la
  Carpeta de importación local.
* [Streams](./STREAMS.md) — la salida de audio del lado
  del oyente.
* [`docs/operator/DEVICE_MISSING.md`](../../operator/DEVICE_MISSING.md)
  — cuando un dispositivo configurado previamente
  desaparece.
