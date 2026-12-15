# Streams

> **Dónde está usted en el manual.** Este capítulo cubre
> los **streams salientes** — lo que RASTATIME publica a
> los oyentes. Para los *entrantes*, vea
> [Webstreams](./WEBSTREAMS.md). Para la salida de
> tarjeta de sonido del lado de la máquina-operador, vea
> [Máquina local](./LOCAL_MACHINE.md).

Un **stream** es un mountpoint Icecast (o Shoutcast) que
RASTATIME emite a los oyentes. Una emisora puede
configurar hasta **cuatro streams de salida**:

- **Calidad principal** (192-320 kbps) para oyentes
  escritorio / fijos.
- **Calidad móvil** (96-128 kbps) para oyentes celulares.
- **Sin pérdida / archivo** (FLAC).
- **Reserva / standby**.

---

## 1. La página de configuración Streams

Configuración → **Streams**. Cada una de las cuatro
tarjetas de stream tiene el mismo conjunto de campos.

### Campos por stream

| Campo | Notas |
|---|---|
| **Habilitado** | Interruptor maestro. |
| **Tipo** | **Icecast** (recomendado), **Shoutcast**, **Custom**. |
| **Servidor / Puerto** | `localhost:8000` para la instalación por defecto. |
| **URL para oyentes** (solo lectura) | Desde 2026-10-04 una salida en el Icecast local se publica como `<URL pública>/stream/<mount>` (p. ej. `https://rastatime.example.org/stream/rastatime`): el servidor web pasa `/stream/` a Icecast, así el reproductor, los widgets y los códigos de inserción usan la misma dirección en la LAN y en Internet, y el puerto 8000 queda interno. Una salida a un Icecast remoto conserva su `http://host:puerto/mount`. |
| **Mount** | El path URL del mountpoint, con `/` inicial. ej. `/rastatime`. |
| **Usuario fuente / Contraseña** | Credenciales que Icecast espera de un cliente source. |
| **Formato** | **MP3**, **AAC**, **OGG Vorbis**, **OPUS**, **FLAC**. |
| **Bitrate** | Kbps. La decisión más consecuente por stream; vea §2. |
| **Canales** | **Estéreo** (por defecto), **Mono**. |
| **Frecuencia de muestreo** | 44,1 o 48 kHz. Mantenga **44,1 kHz** para MP3 / AAC / OGG: es la frecuencia con la que mezcla el playout, así no hay remuestreador en la cadena (un flujo a 48 kHz lo remuestrea FFmpeg antes del codificador; inofensivo pero innecesario). **Opus necesita 48 kHz** y se fija en ese valor. Un cambio reinicia el codificador en la siguiente transición archivo-archivo; reinicie después el servicio de reserva para que el punto de montaje de respaldo coincida (desde el 2026-10-25). |
| **Nombre de stream / URL / Género / Descripción** | Metadatos ICY anunciados a los oyentes. Desde el 2026-09-13 se renderizan los cuatro; un Nombre o una Descripción vacíos recurren al nombre de la emisora (Icecast mostraba "Unspecified name"). |

### Stream Label y Off Air Metadata

Lo que los oyentes ven como título "sonando ahora" en su reproductor.
Ambos campos están en la página Streams sobre los bloques por stream; el
nombre de la emisora viene de Configuración → General.

| Fuente en el aire | Artist - Title | Show - Artist - Title | Station name - Show name |
|---|---|---|---|
| Pista programada | Artista - Título | Programa - Artista - Título | RASTATIME - Programa |
| Webstream con títulos propios | título del flujo fuente | Programa - título del flujo fuente | RASTATIME - Programa |
| Webstream sin títulos, Line-In | RASTATIME - Programa | RASTATIME - Programa | RASTATIME - Programa |
| DJ (BUTT / Mixxx) | título enviado por el software DJ, si no RASTATIME - Programa | Programa - título enviado por el software DJ, si no RASTATIME - Programa | RASTATIME - Programa |
| Nada programado | texto Off Air Metadata | texto Off Air Metadata | texto Off Air Metadata |

- **Off Air Metadata** sustituye el título de la última pista en cuanto no
  hay nada en el aire (antes del 2026-09-13 el título viejo permanecía horas).
  Desde el 2026-11-16 espera hasta que no haya habido nada en el aire
  durante **5 segundos**: un hueco más corto, como el momento antes de que
  un flujo web o un Line-In tome el relevo, deja el título.  Lo mismo vale
  para el Live Text.
- Un cambio en cualquiera de los dos campos surte efecto en el siguiente
  refresco de la parrilla (unos dos minutos), sin reinicio.
- La etiqueta se escribe en los metadatos de título del flujo: aplica a
  MP3/AAC (ICY), a OGG (in-band) y a las grabaciones.

### Normalización de sonoridad (ReplayGain / EBU R128)

Iguala el nivel de las pistas programadas para que una grabación folk
suave y una mezcla de club potente lleguen a los oyentes con la misma
sonoridad.  Tres modos, elegidos en la página Streams; cada descripción
está disponible como icono de ayuda junto a su campo.

Desde el 2026-10-08 los ajustes de sonoridad y el procesado de salida
(Stereo Tool) de abajo comparten el segmento **Procesado de audio**, bajo
Stream Label y Off Air Metadata.  Como los segmentos de Settings →
General, empieza plegado: haga clic en su barra para abrirlo.  Tras
guardar con un valor no válido se abre solo.  El control deslizante
*Replay Gain Modifier* (solo en modo ReplayGain) está justo debajo del
modo.

| Modo | Qué hace |
|---|---|
| **Desactivado** | Cada pista se reproduce a su propio nivel. |
| **ReplayGain** | El valor ReplayGain medido al importar más el control *Replay Gain Modifier* (el comportamiento de versiones anteriores). |
| **EBU R128** | Cada pista se mide según la norma de sonoridad de radiodifusión (ITU BS.1770 / EBU R128) y se reproduce a la **Sonoridad objetivo**; un limitador de picos en el bus de salida respeta el **Techo de pico real**. |

Ajustes para EBU R128:

- **Sonoridad objetivo (LUFS)** — la sonoridad integrada a la que se
  reproduce cada pista.  EBU R128 establece −23 LUFS para radiodifusión;
  los flujos web suelen usar objetivos más altos entre −18 y −16 LUFS.
  El valor es libre; −23 es el valor predeterminado.
- **Techo de pico real (dBTP)** — el nivel que ningún pico puede superar
  (predeterminado −1 dBTP).  Una pista silenciosa se amplifica solo hasta
  donde lo permite su pico real medido; el limitador del bus se encarga
  del resto.
- **Medición de sonoridad** — los archivos importados a partir de ahora
  se miden automáticamente.  *Medir ahora los archivos que faltan* pone
  en cola cada archivo sin medición para el analizador; *Volver a medir
  todo* toda la biblioteca.  La medición se ejecuta en segundo plano,
  unos segundos por archivo; la línea «Medidos: N de M archivos» muestra
  el estado tras recargar la página.  Hasta que una pista esté medida,
  se reproduce con su valor ReplayGain desplazado al objetivo.

Notas:

- Un cambio de modo, objetivo o techo surte efecto en la siguiente
  actualización de la programación (unos dos minutos) para las ganancias
  de las pistas; el limitador del bus lo aplica el reinicio planificado
  del playout en el siguiente límite de pista.
- Las fuentes en directo (DJ, flujo web, entrada de línea) no se ven
  afectadas por esta etapa; su nivel es el que entrega la fuente.
- Los valores medidos se guardan por archivo (sonoridad integrada, pico
  real, rango de sonoridad) y se conservan al cambiar los ajustes.

### Procesado de salida (Stereo Tool)

Opcional, desactivado por defecto.  Cuando está activado, el playout pasa
toda la salida - cada stream Icecast, la grabación 24/7 y el Main Output -
por [Stereo Tool](https://www.thimeo.com/stereo-tool/) mediante el
operador `stereotool()` de Liquidsoap: un procesador de radiodifusión con
controlador de sonoridad BS.1770, procesado multibanda y limitador final.
Esta etapa hace que el stream que mide un socio de distribución sea
conforme a R128 sea cual sea la fuente; la normalización de sonoridad de
arriba solo iguala los archivos.  La descripción de cada campo está
disponible como icono de ayuda: junto al interruptor y, en los tres
campos de debajo, a la derecha de la etiqueta.

| Campo | Significado |
|---|---|
| **Procesado de salida (Stereo Tool)** | El interruptor.  Desactivado por defecto; una emisora sin Stereo Tool simplemente lo deja apagado. |
| **Biblioteca Stereo Tool (DLL)** | Ruta completa de la biblioteca Stereo Tool de 64 bits para Liquidsoap en el equipo del estudio (página de descargas de Stereo Tool).  La página muestra si el archivo existe; el ajuste solo se usa en ese caso. |
| **Preset de Stereo Tool (.sts)** | Opcional.  Un preset exportado desde la aplicación Stereo Tool; sin preset, la biblioteca arranca con sus valores por defecto, que no procesan nada.  RASTATIME incluye `config/stereotool/rastatime-r128-transparent.sts` *(desde 2026-10-21)*: sin procesamiento, solo un limitador de pico real a −1 dBTP sin cambio de nivel: la parte de picos de EBU R128, mientras la parte de sonoridad viene de las fuentes ya niveladas.  Desde 2026-11-09 también `config/stereotool/rastatime-16-clean.sts`: el mismo limitador con +7 dB delante; el programa nivelado sale a −16 LUFS (picos a −1 dBTP), sin AGC, nada regula la ganancia; el stream deja de ser conforme a R128 (−23 LUFS) y una alimentación R128 necesita su propio punto de montaje.  Mediciones en el README adjunto. |
| **Clave de licencia de Stereo Tool** | La clave de su cuenta de Stereo Tool.  Se guarda en el servidor y no se muestra de nuevo; dejar en blanco para conservar la clave guardada, escribir `CLEAR` para eliminarla.  Sin licencia, la biblioteca funciona con las restricciones de la versión gratuita. |

Notas:

- Un cambio se aplica con el reinicio planificado de Liquidsoap del
  playout (momento tranquilo o siguiente límite de pista), como cualquier
  otro ajuste integrado en el script de Liquidsoap.
- Red de seguridad: un archivo de biblioteca ausente deja la salida
  intacta, y si la nueva instancia de Liquidsoap no se mantiene en marcha
  tras un arranque con Stereo Tool (biblioteca incompatible, licencia
  rechazada), el playout la reinicia **sin** Stereo Tool, lo mantiene
  apagado hasta el siguiente reinicio de PLAYOUT y emite el aviso de
  preflight `stereotool_unavailable`.  La emisión nunca depende del plugin.
- Stereo Tool añade latencia de procesado a todo lo que sigue; la parrilla
  no se ve afectada, cada salida se desplaza en la misma cantidad.

### Insignia de estado del stream

| Insignia | Significado |
|---|---|
| ● **Conectado** (verde) | Playout conectado; emitiendo. |
| ◐ **Conectando** (amarillo) | En medio de intento de conexión. |
| ● **Desconectado** (rojo) | Playout no puede conectarse. |
| ◯ **Deshabilitado** (gris) | Stream configurado pero interruptor apagado. |

La insignia se actualiza cada 5 segundos vía el endpoint
`/api/v2/streams`.

> **Desde el 2026-11-02.** Cuando Icecast responde pero falta el mount,
> la caja de estado muestra el último mensaje del propio motor de
> playout (p. ej. «Liquidsoap reports: Connection failed: 401,
> Authentication Required» con una contraseña de fuente incorrecta) en
> lugar del aviso genérico «Icecast is running»; guardar la página lo
> borra. Guardar también rechaza un stream **habilitado** sin
> mountpoint, con puerto fuera de 1-65535 o sin contraseña de fuente
> (escrita o ya guardada): los problemas se listan en rojo sobre el
> formulario y no se guarda nada hasta corregirlos. En una base de datos
> nueva elija un **Stream Label** si ninguno está marcado; el primero es
> el predeterminado.

> **Consejo del operador.** Una insignia roja en Stream 1
> significa que los oyentes no oyen nada. Verifique
> Icecast (`Get-Service icecast2`), credenciales, puerto
> 8000.

---

## 2. Elegir un bitrate

| Caso de uso | Formato | Bitrate | Canales | Freq. |
|---|---|---|---|---|
| Música, calidad principal | MP3 | 192 kbps | Estéreo | 44,1 kHz |
| Música, premium / fans FLAC | MP3 | 320 kbps | Estéreo | 44,1 kHz |
| Música, archivo FLAC | FLAC | ~700-1000 kbps | Estéreo | 44,1 kHz |
| Talk-show / hablado | MP3 | 96 kbps | Mono | 44,1 kHz |
| Móvil / celular | AAC | 64 kbps | Estéreo | 44,1 kHz |
| Reserva / debug | MP3 | 128 kbps | Estéreo | 44,1 kHz |

### Matemática de ancho de banda

Cada stream habilitado usa ancho de banda =
`bitrate × oyentes_concurrentes_máx`. Un stream 192 kbps
con 50 oyentes concurrentes usa ~9,6 Mbps salientes.

Para más de ~50-100 oyentes, ejecute Icecast en un
servidor cloud con un uplink grueso.

---

## 3. Fuentes en vivo

Además del contenido planificado, RASTATIME acepta dos
conexiones de **fuente en vivo** por programa:

| Fuente | Propósito |
|---|---|
| **Show DJ** | Login por-programa. El presentador principal del programa se conecta desde cualquier lugar. |
| **Master DJ** | Login a nivel emisora. Un productor / ingeniero puede tomar el control en cualquier momento. |

Cuando una fuente en vivo se conecta, el conmutador de fuentes
enruta su audio a la salida en lugar del contenido programado y
vuelve a la programación cuando se desconecta. Desde el 2026-09-09 el
motor comunica cada conexión y desconexión a la emisión en el
momento en que ocurre, así que el cambio es inmediato; la emisión
solo lo verifica por su enlace de mandos (ajuste de máquina
`RASTATIME_DJ_RECONCILE_SECONDS`, 600 segundos por defecto). Un DJ
que simplemente cierra la conexión se detecta dentro del tiempo de
espera de red del motor, 5 segundos (ajuste de máquina
`RASTATIME_HARBOR_TIMEOUT_SECONDS`); un DJ cuya conexión se congela más
tiempo es desconectado y debe reconectarse, cosa que BUTT hace solo.
Desconectar a un DJ desde el panel es inmediato.

> **Consejo del operador.** Master DJ tiene precedencia
> sobre Show DJ.

**Switch Transition Fade (s)** (Settings → Streams, desde el 2026-09-28,
valor inicial 1 s) da forma al relevo: cuando un DJ se conecta, entra en
antena de inmediato y la programación se desvanece por debajo durante
estos segundos; cuando el DJ se desconecta, el DJ se desvanece durante el
mismo tiempo y la programación vuelve al instante a volumen completo. 0 =
cambio seco. La cadena de audio aplica el valor unos segundos después de
guardar (reinicio planificado en un momento tranquilo o en un límite de
pista). Antes del 2026-09-28 el campo no tenía efecto; ambos sentidos
eran un cambio de 50 ms.

**Level live DJ inputs** (Settings → Streams → DJ Hand-over, desde el
21/11/2026, activado por defecto) lleva la Master Source y la Show
Source a la sonoridad con la que suena la biblioteca (-23 LUFS).  Los
archivos de la biblioteca se nivelan uno a uno al importarlos; el
software de un DJ envía al nivel al que está ajustado - el codificador
de una escuela llegaba unos 10 dB más alto que la programación, y el
procesado de salida hace esa diferencia más audible en lugar de
igualarla.  El control es lento a propósito: los pasajes fuertes se
bajan en unos dos segundos y los suaves se suben en unos diez; el
silencio y un micrófono silenciado no se suben, y la corrección queda
entre -24 y +12 dB (una fuente más baja de unos -35 LUFS sigue más baja
que la programación).  Cuando un DJ sale al aire, los primeros uno o dos
segundos conservan su propio nivel; el limitador recoge los picos.  Los
webstreams y las entradas de línea no se tocan: tienen su propia *Input
Gain*.  La cadena de audio aplica un cambio en su próximo reinicio
planificado.

En la página Streams, la sección **Transmisión en vivo** tiene tres
bloques: **Relevo del DJ** (el fundido de arriba), **Master Source** y
**Show Source** (los datos de conexión, vea *Conectarse como Fuente en
vivo* más abajo).  Desde el 2026-10-08 la explicación de una línea de
cada bloque es un icono de ayuda a la derecha de su título.

### Conectarse como Fuente en vivo

Los presentadores usan cualquier software de difusión de
audio (BUTT, Mixxx, RadioDJ, SAM Broadcaster) configurado
con:

| Campo | Valor |
|---|---|
| Servidor | Hostname / IP público de la emisora |
| Puerto | El **Master Source Port** / **Show Source Port** que muestra Ajustes → Streams (8001 por defecto; 8000 es el puerto de oyentes) |
| Mount | El **Master Source Mount** / **Show Source Mount** que muestra Ajustes → Streams (`main` y `show` por defecto) |
| Usuario | Master DJ: el usuario de Ajustes → Streams → **Master Source**. Show DJ: el login RASTATIME de un presentador registrado, o el usuario personalizado de la sección **Entrada de stream en vivo** del programa |
| Contraseña | La contraseña correspondiente |
| Formato | MP3 |

> **Cómo funciona bajo el capó.** El puerto de entrada source es
> un harbor de Liquidsoap dentro del motor de emisión. Cada
> login se comprueba en el momento de conectar (desde el
> 2026-09-10): el motor pregunta a la emisión, la emisión
> pregunta a la aplicación web, que aplica los ajustes de arriba.
> Para el Show DJ cuenta el programa que está en antena ahora
> mismo, o el siguiente si empieza dentro de 5 minutos (vea abajo).
> Solo mientras la propia emisión no esté accesible el
> motor recurre a la contraseña estática del harbor de
> `rastatime.conf`. Vea ARCHITECTURE §23.27 (addendum 2026-09-10).

#### Conectarse hasta 5 minutos antes del programa

Desde el 2026-11-16 un Show DJ puede conectarse hasta **5 minutos
antes** del inicio del programa (valor fijo).  El login del programa
siguiente se acepta, el software de emisión muestra «conectado» y
puede comprobarse, pero el DJ queda **fuera de antena** hasta que
empieza el programa; el programa en antena sigue sin cambios.  Al
inicio el DJ está en antena al segundo, sin el hueco de búfer habitual.

- Mientras un DJ espera, el bloque **Status** de la cabecera muestra
  *espera hasta 10:07* en lugar de *Show Source* (texto completo en la
  información emergente); el interruptor queda apagado.  La luz ON AIR,
  el título actual de la cabecera y el widget now-playing siguen con el
  programa en antena hasta que empieza el programa del DJ.
- Si el DJ se desconecta mientras espera, nada cambia en antena.
- El punto de montaje Show Source admite un solo cliente a la vez:
  mientras el DJ del programa en antena está conectado, nadie puede
  conectarse antes.  El DJ siguiente entra en cuanto el anterior se
  desconecta.
- Más de 5 minutos antes, los logins se rechazan como antes (no cuentan
  para el freno contra fuerza bruta).  Vea ARCHITECTURE §23.119.

#### La Show Source termina con el programa

Desde 2026-11-18 un DJ de programa sale del aire **al final del
programa**, al segundo, aunque el software de emisión siga enviando.
El programa siguiente empieza puntual con su primer elemento; el DJ se
desvanece por debajo durante el *Switch Transition Fade* y se le
desconecta unos 1,5 segundos después.  Antes, un DJ que seguía
conectado dejaba fuera del aire el inicio del programa siguiente.

- El final sigue al calendario: si mueve el final de un programa en
  directo en curso, el final del DJ se mueve con él en la siguiente
  actualización de la parrilla (unos dos minutos; enseguida tras un
  cambio en el calendario).
- Si el programa que empieza en el mismo instante acepta el **mismo
  login** (el mismo presentador o el mismo login personalizado), el DJ
  sigue en el aire dentro de él y termina con ese programa.
- El software del DJ puede volver a conectarse tras la desconexión; el
  login se rechaza entonces porque el programa ha terminado (no cuenta
  para el freno de fuerza bruta), salvo que el próximo programa del DJ
  empiece en menos de 5 minutos.
- Nada del programa que sonaba **antes** del DJ vuelve: la pista que
  estaba en el aire cuando el DJ tomó el control se descarta al final
  del programa.  Si el programa siguiente empieza con un archivo
  (jingle de la hora, teaser, intro), ese archivo arranca en el mismo
  instante en que el DJ sale del aire.  Si empieza con un webstream,
  una entrada de línea u otro DJ, hay silencio hasta que esa fuente
  esté en el aire.
- La **Master Source** nunca se termina así: es la prioridad
  deliberada.
- Por el búfer del harbor, los oyentes oyen al DJ con unos 5 segundos
  de retraso: lo que está en el aire al final del programa se envió 5
  segundos antes.  Un DJ debería planear su última palabra en
  consecuencia.

Véase ARCHITECTURE §23.121.

#### Aviso: un inicio de sesión de DJ rechazado una y otra vez

Desde el 2026-12-01 un banner avisa cuando **el mismo inicio de sesión
desde la misma dirección** se ha rechazado durante al menos **15 minutos**
con al menos **100 intentos**, por ejemplo *Inicio de sesión de programa
'nombre' rechazado 680 veces en 26 min desde las 10:00 (no es presentador
del programa en antena)*.  Casi siempre se trata de un software de emisión
con reconexión automática que sigue en marcha antes o después del
programa.  Cada intento rechazado cuesta al motor de audio memoria que solo
devuelve en su próximo reinicio; pida por ello al DJ que detenga el
software.

- La comprobación se hace cada 15 minutos: el aviso aparece entre 15 y 30
  minutos después del primer rechazo y desaparece como mucho 15 minutos
  después del último.  Un DJ que se conecta unos minutos antes de tiempo
  no lo activa.
- El banner nombra la fuente y el inicio de sesión, nunca la dirección; la
  dirección figura en el registro del playout.
- Con **Pre-flight warnings** marcado en Settings → Alerts, el aviso sale
  también por correo electrónico y Telegram.

Véase ARCHITECTURE §23.142.

#### El programa bajo un DJ

Mientras un DJ está en el aire, el programa planificado no se oye, pero
**sigue corriendo sin oírse** (en prueba desde el 2026-11-19, estándar
desde el 2026-11-30): las pistas empiezan, se funden y terminan en sus
filas exactamente como sin DJ.  En el momento en que el DJ deja de estar
en el aire - se desconecta, la conexión se atasca, el programa
termina -, los oyentes oyen el programa donde está la parrilla, sin
reentrada.

- Esto vale para los **archivos**.  Un webstream o una entrada de línea
  que toquen mientras un DJ está en el aire siguen empezando cuando el
  DJ se va.
- Un webstream o una entrada de línea cuya fila **termina** mientras un
  DJ está en el aire se cierra al final de su fila (desde el
  21/11/2026) - si el DJ se va dejando un hueco, no vuelve.
- El título del stream, el Live Text y las grabaciones no se ven
  afectados: bajo un DJ siguen al DJ; cuando vuelve el programa, se
  envía de nuevo el título de la pista en curso.
- En cada devolución RASTATIME comprueba que el programa está realmente
  donde la parrilla lo espera; si no, retoma la pista en curso en la
  posición que ha alcanzado la parrilla.
- **Interruptor de emergencia:** con el ajuste de máquina
  `RASTATIME_SCHEDULE_UNDER_DJ=0` (entorno del servicio
  RASTATIME-PLAYOUT) el programa está parado bajo un DJ como antes del
  19/11/2026: los archivos solo se anotan, y cuando el DJ se va,
  RASTATIME retoma la pista en curso en la posición que ha alcanzado la
  parrilla.  Un cambio requiere reiniciar RASTATIME-PLAYOUT, que
  reinicia una vez el motor de audio (unos 12 segundos sin sonido) -
  elija un momento tranquilo.  Una entrada
  `RASTATIME_SCHEDULE_UNDER_DJ=1` del periodo de prueba puede quedarse o
  eliminarse; no cambia nada.

Véase ARCHITECTURE §23.122.

---

## 4. Monitorear la salud de streams

### Desde la interfaz

Configuración → Streams muestra la insignia por stream.
La página **Estado del sistema** resume estado de
conexión por stream, contador de oyentes actual, pico de
oyentes hoy.

### Desde la interfaz admin Icecast

`http://<servidor>:8001/admin/`.

### Desde la API

`GET /api/v2/streams` devuelve el estado completo de cada
stream como JSON.

---

## 5. Auth de stream (lado del oyente)

Por defecto, todos los streams son **públicos**. Para
restringir la escucha:

1. Configurar auth de oyente en `config/icecast.xml`.
2. Reiniciar Icecast.
3. El script `icecast-auth.php` autentica contra
   `cc_subjs`.

---

## 6. Múltiples servidores Icecast

Cada uno de los cuatro streams puede apuntar a un
**servidor Icecast diferente**:

- **Local + cloud**: Stream 1 a Icecast local, Stream 2 a
  Icecast cloud.
- **Distribución geográfica**: Stream 1 a Icecast EU,
  Stream 2 a Icecast US.

> **Cómo funciona bajo el capó.** Cada stream mapea a una
> fuente `libvlc_VLM`. Vea ARCHITECTURE §10.

---

## 7. Preguntas frecuentes

### "¿Cuántos oyentes concurrentes puede manejar RASTATIME?"

RASTATIME mismo solo codifica una vez por stream. La
capacidad de oyentes depende de Icecast (maneja miles en
hardware modesto) y del uplink de red.

### "¿Puedo tener una salida HLS / DASH?"

No directamente — use un repackager externo
(`ffmpeg -i icecast-url -hls_time 6 ...`).

### "¿Por qué el contador de oyentes de mi stream está siempre en 0?"

Tres posibilidades: nadie está escuchando, la insignia
está mal (refresque la página), o los oyentes se conectan
a un mountpoint diferente.

### "Cambié el bitrate pero los oyentes dicen que suena igual."

La mayoría del software de reproductor cachea la
conexión. Los oyentes necesitan reconectarse.

### "¿Puedo cambiar el bitrate del stream mientras está reproduciendo?"

Sí. Los oyentes ven ~5 s de silencio durante la
reconexión.

### "¿Cómo añadir metadatos ICY?"

Ya están: el playout etiqueta cada paquete de metadatos según **Stream
Label** (vea §1), muestra el texto **Off Air Metadata** mientras no hay
nada en el aire, y pasa los títulos que envía un webstream o el software
DJ por la misma etiqueta.  Una fuente en vivo sin títulos propios se
etiqueta con el programa en curso.

---

## A dónde ir después

* [Máquina local](./LOCAL_MACHINE.md) — la salida de
  tarjeta de sonido del lado de la máquina-operador.
* [Panel](./DASHBOARD.md) — salud rápida de streams
  visible en cada página.
* [Webstreams](./WEBSTREAMS.md) — el contrapunto
  *entrante*.
* [`docs/operator/CRASH_RECOVERY.md`](../../operator/CRASH_RECOVERY.md)
  — cuando un stream se vuelve rojo.
