# Grabación 24/7 (Record-per-Hour)

> **Dónde está en el manual.** Esta es la función de
> **Grabación 24/7** para toda la estación, configurada en
> [Configuración → Máquina local](./LOCAL_MACHINE.md). Es la
> compañera permanente de la [Grabación por
> programa](./RECORD_PER_SHOW.md).

La **Grabación 24/7** graba de forma continua todo lo que sale
al aire — las 24 horas, independientemente de los programas — y
lo divide en **un archivo por hora de reloj** - o, desde
2026-12-17, en tramos de 30, 15 o 10 minutos (**Split every**,
§3.1). Captura los
huecos que la grabación por programa se pierde (relleno de
Auto-DJ, silencios entre programas, contenido no planificado,
emergencias), lo que la hace la herramienta adecuada para
**archivos de cumplimiento, escucha diferida / recuperación y
copia de seguridad de emergencia**.

Como el grabador por programa, es una **toma de salida**
paralela sobre el bus de audio interno de Liquidsoap: no cambia
nada de cómo se planifica o reproduce la estación — solo
escucha el audio al aire y lo escribe en el disco.

---

## 1. Grabación 24/7 vs. por programa

Los dos grabadores son independientes y pueden funcionar a la
vez, en **carpetas separadas**.

| | Por programa | 24/7 |
|---|---|---|
| **Alcance** | Un archivo por programa marcado «grabar» | Un archivo por hora de reloj (o cada 30 / 15 / 10 minutos), siempre activo |
| **Captura** | Solo mientras un programa grabado está al aire | Todo, 24/7 (incl. huecos, relleno, emergencias) |
| **Configurado** | Por programa (Calendario) | Una vez (Configuración → Máquina local) |
| **Nombre de archivo** | `<YYYY-MM-DD HH-MM-SS> - <programa>.<ext>` por defecto, ajustable (desde 2026-12-17) | `<YYYY-MM-DD HH-MM>.<ext>` (inicio del tramo; `HH-00` con horas en punto) |
| **Calidad** | MP3 320 kbps fijo | Formato + tasa de bits a elección (predet. 192 kbps MP3) |
| **Archivos de marcas** | No | Sí (`.cues.json` por archivo) |

> **¿Por qué dos grabadores?** El modo por programa da un
> archivo limpio, titulado por programa, para los programas que
> le importan. El modo 24/7 da un archivo ininterrumpido de
> toda la emisión para cumplimiento y escucha diferida. Muchas
> estaciones usan ambos.

---

## 2. Cómo funciona

Un segundo bloque `output.file` de Liquidsoap toma el mismo bus
de audio interno que alimenta las salidas Icecast públicas, y
rota a un archivo nuevo en cada límite de la duración elegida (cada
hora en punto, o cada 30 / 15 / 10 minutos según el reloj):

```liquidsoap
output.file(
  id="recording_hourly",
  reopen_when=rec247_reopen,   # verdadero cuando empieza un tramo nuevo
  fallible=true,
  %ffmpeg(format="mp3", %audio(codec="libmp3lame", b="192k")),
  {rec247_path()},             # <carpeta>/<YYYY-MM-DD>/<YYYY-MM-DD HH-MM>.mp3
  bus,
)
```

El bloque se renderiza en el script Liquidsoap en ejecución
**solo cuando activa la función**; de lo contrario es un
comentario sin efecto y el flujo en directo queda intacto.

> **Escrita por Liquidsoap.** Como la grabación por programa,
> la 24/7 la provee `output.file` de Liquidsoap en el bus
> interno (Liquidsoap es el único motor de playout desde el
> 2026-09-10).

---

## 3. Activar la grabación 24/7

**Configuración → Máquina local → «24/7 Recording Folder»** (la
sección justo encima de «Show Recording Folder»):

| Campo | Significado |
|---|---|
| **Enable** | Interruptor principal. Se requiere una carpeta si está activado. |
| **Folder path** | Ruta absoluta en esta máquina — creada al guardar si no existe. Dentro o fuera del árbol del proyecto (p. ej. `C:\rastatime\recordings-247` o `D:\rec247`). Manténgala **separada** de la Show Recording Folder. |
| **Format** | MP3 / AAC / OGG (Vorbis) / Opus. Predet. **MP3**. |
| **Bitrate** | 96–320 kbps. Predet. **192** (calidad de archivo, ~la mitad del disco de 320). |
| **Split every** | *(desde 2026-12-17)* 60 / 30 / 15 / 10 minutos - cada cuánto empieza un archivo nuevo. Predet. **60**. Surte efecto sin reinicio, véase [§3.1](#31-split-every-desde-2026-12-17). |
| **Delete after (days)** | Ventana de limpieza automática. `0` = conservar para siempre. |
| **Copy finished hours to** | *(desde 2026-12-06)* Segunda carpeta que recibe una copia de cada hora terminada, véase [§6.5](#65-copiar-las-horas-terminadas-a-una-segunda-carpeta-desde-2026-12-06). Vacío = desactivado. No hace falta reiniciar el playout. |
| **Delete the original after the copy** | *(desde 2026-12-06)* Desactivado por defecto; elimina una hora de la carpeta 24/7 en cuanto su copia está verificada, véase [§6.5](#65-copiar-las-horas-terminadas-a-una-segunda-carpeta-desde-2026-12-06). |

Pulse **Save**, luego **reinicie el servicio de playout** para
aplicar (véase [§5](#5-aplicar-los-cambios)). La línea de estado
se lo recuerda.

> **Bajo el capó.** Save guarda las claves cc_pref
> `local_247_recording_{enabled,folder,format,bitrate,retention_days}`.
> Al arrancar el playout se leen y se renderizan en
> `rastatime.liq`; el demonio de limpieza y el escritor de
> marcas también las leen.

### 3.1 Split every *(desde 2026-12-17)*

**Split every** fija cuánto dura un archivo de la grabación 24/7:
**60 minutos** (por defecto, un archivo por hora de reloj como
antes), **30**, **15** o **10 minutos**.  Los archivos empiezan
siempre según el reloj - con 15 minutos a las 14:00, 14:15, 14:30 y
14:45 - y llevan el nombre de su inicio: `2026-12-17 14-15.mp3`.  Con
60 minutos los nombres siguen siendo `HH-00` como antes.

Para qué sirven tramos más cortos: la
[carpeta de copia](#65-copiar-las-horas-terminadas-a-una-segunda-carpeta-desde-2026-12-06)
y la [exportación para escuchar más tarde](#66-exportación-para-escuchar-más-tarde-a-rastarewind-desde-2026-12-06)
solo toman un archivo cuando está terminado.  Con 60 minutos, un
programa que termina a las 14:07 espera al final del archivo de las
14:00, a las 15:00; con 15 minutos, solo hasta las 14:15.  Medido
sobre los programas de un mes, la espera desde el final de un
programa hasta el final de su archivo es de media 26 minutos con 60,
10 con 30, menos de 3 con 15 y 2 con 10 minutos (como mucho 59 / 29 /
14 / 9), más los pocos minutos que necesitan la copia o la
exportación.

Un cambio **nunca recorta un archivo**: se aplica desde la primera
hora en punto al menos diez minutos después de pulsar **Save**
(guardado a las 14:52: desde las 16:00; a las 14:49: desde las
15:00).  Hasta entonces, la línea bajo el campo indica en naranja qué
duración vale hasta cuándo.  **No hace falta reiniciar** - el playout
pasa la nueva duración al grabador en su próxima actualización, y el
grabador cambia por sí mismo a esa hora en punto.  Guardar de nuevo la
duración vigente anula un cambio que aún no ha empezado.

A tener en cuenta:

- Tramos más cortos significan más archivos: 24 al día con 60
  minutos, 48 con 30, 96 con 15 y 144 con 10 (cada uno con su archivo
  de marcas si algo empezó o terminó en él).  El espacio en disco es
  el mismo.
- La limpieza (§6) borra carpetas de día enteras y no se ve afectada.
- Con la exportación para escuchar más tarde activada, RASTAREWIND
  recibe tramos con el nombre `HH-MM` y debe unirlos sin cortes; la
  página muestra un aviso.  **Acuerde una duración inferior a 60
  minutos con el equipo de RASTAREWIND antes de cambiar** (interfaz
  revisión g, véase §6.6).

---

## 4. Dónde viven las grabaciones

```
   <carpeta>\<YYYY-MM-DD>\<YYYY-MM-DD HH-MM>.<ext>
   <carpeta>\<YYYY-MM-DD>\<YYYY-MM-DD HH-MM>.cues.json
```

Ejemplo (carpeta `C:\rastatime\recordings-247`, MP3, **Split every**
60 minutos):

```
   C:\rastatime\recordings-247\2026-06-05\2026-06-05 14-00.mp3
   C:\rastatime\recordings-247\2026-06-05\2026-06-05 14-00.cues.json
```

Con 15 minutos, la hora desde las 14:00 son cuatro archivos,
`2026-06-05 14-00`, `14-15`, `14-30` y `14-45`.

Las horas son el **reloj local del ordenador del estudio**,
para que el nombre del archivo coincida con lo que estaba al
aire; un nombre es el inicio de su archivo.  Los archivos rotan en
cada límite; la transición es sin cortes (ningún hueco audible entre
archivos).

### 4.1 Archivos de marcas (cue sidecars)

Junto a cada archivo de audio horario hay un **archivo de
marcas** JSON que señala lo que ocurrió durante esa hora, para
que un futuro reproductor de recuperación salte directo a un
programa o pista:

```json
{
  "version": 1,
  "recording": "2026-06-05 14-00.mp3",
  "hour_start": "2026-06-05T14:00:00",
  "audio_start": "2026-06-05T14:00:00",
  "audio_start_offset": 0.0,
  "marks": [
    {"t": 0.0,   "kind": "show",  "event": "start", "name": "Tarde"},
    {"t": 0.0,   "kind": "track", "event": "start", "show": "Tarde",
                 "title": "Song A", "artist": "Artist A"},
    {"t": 183.4, "kind": "track", "event": "end"},
    {"t": 600.0, "kind": "webstream", "event": "start", "show": "Noticias"}
  ]
}
```

`t` es el desplazamiento **en segundos desde el inicio de la
hora** - más exactamente desde el inicio del archivo: con **Split
every** por debajo de 60 minutos, `hour_start` es el inicio del tramo
(14:15:00, la clave conserva su nombre) y el archivo de marcas lleva
además `segment_minutes` (15).  `kind` es `track` / `show` /
`webstream` / `linein`; `event` es `start` / `end`. Los límites de
programa se deducen de un cambio de programa, así que cubren todo
programa con contenido. Una pista que cruza un límite tiene su
`start` en el archivo de marcas del archivo anterior y su `end` en
el nuevo.

Desde el 16/09/2026 el archivo de marcas anota también cuándo se
creó el archivo de audio de la hora: `audio_start` (hora local) y
`audio_start_offset` (segundos después de `hour_start`). Una hora
completa tiene desplazamiento 0; la primera hora parcial tras un
reinicio - cada día tras el reinicio de las 04:00 - empieza más
tarde, y un reproductor se sitúa entonces en
`t - audio_start_offset` dentro de ese archivo.

> **La hora repetida del cambio al horario de invierno (desde el 28/10/2026).**
> Cuando los relojes se atrasan, la hora de pared muestra 02:xx dos
> veces.  La grabadora escribe la segunda pasada en `<hora>-00.2.<ext>`,
> y el archivo de marcas hace lo mismo: la segunda hora real recibe
> `<hora>-00.2.cues.json`.  Cada archivo lleva `hour_start_utc` y
> `utc_offset`, sus `parts` solo enumeran los archivos de audio de su
> propia hora, y `t` cuenta desde el inicio de esa hora.  Un reinicio
> dentro de una hora normal sigue añadiendo una segunda parte de audio al
> mismo archivo.

---

## 5. Aplicar los cambios

> **Desde el 16/09/2026 no hace falta ningún reinicio manual.** La
> reproducción detecta un cambio guardado en su siguiente actualización
> de la programación (en menos de dos minutos), vuelve a generar el
> script y reinicia Liquidsoap en el siguiente momento tranquilo, o, con
> una programación 24/7, entre dos pistas de archivo. Los oyentes siguen
> conectados a través de los montajes de reserva; la primera hora tras
> el reinicio es un archivo parcial (véase `audio_start` en §4.1); un
> reinicio dentro de una hora continúa en un segundo archivo de esa hora
> (`… HH-00.2.mp3`, el archivo de marcas lista las partes), solo faltan
> los pocos segundos del reinicio. Los
> pasos siguientes siguen siendo la vía manual.

Los ajustes 24/7 se leen al arrancar el playout y se integran
en el script Liquidsoap. Tras guardar un cambio (Enable,
carpeta, formato, tasa de bits), **reinicie el servicio de
playout** para que regenere el script:

- Reinicie el servicio de Windows **RASTATIME-PLAYOUT**
  (regenera `rastatime.liq` y reinicia **RASTATIME-LIQUIDSOAP**).
- Elija un momento de baja audiencia — el reinicio causa una
  breve (~5 s) reconexión del flujo.

La excepción es el valor **Delete after (days)**: el demonio de
limpieza lo relee en cada ciclo, así que un cambio solo de la
retención surte efecto en menos de una hora sin reinicio.  **Split
every** tampoco necesita reinicio (§3.1).

> **Reversión.** Desmarque Enable, guarde y reinicie — el
> bloque grabador ya no se renderiza y el flujo se comporta
> exactamente como antes. Los archivos ya grabados permanecen
> en el disco.

---

## 6. Limpieza automática (retención)

Cuando **Delete after (days)** es mayor que 0, un demonio dentro
del servicio de playout purga carpetas diarias enteras en
cuanto alcanzan esa antigüedad. Funciona aproximadamente una
vez por hora.

Solo toca carpetas diarias con nombre `YYYY-MM-DD` **dentro de
la carpeta 24/7** — su Show Recording Folder y cualquier otro
archivo nunca se ven afectados. `0` desactiva la limpieza
(conservar para siempre).

---

## 6.5 Copiar las horas terminadas a una segunda carpeta *(desde 2026-12-06)*

**Copy finished hours to** indica una segunda carpeta, normalmente
en una unidad de red.  Unos dos minutos después de que termine una
hora - o un tramo más corto, véase **Split every** (§3.1) -, su
archivo de audio (más una segunda parte `… .2.<ext>` si el
grabador la empezó) y su archivo de marcas aparecen allí:

- en la misma carpeta del día que en la carpeta 24/7
  (`<carpeta>\<YYYY-MM-DD>\…`), nombres de archivo sin cambios; el
  archivo de marcas llega después de su audio;
- cada archivo **una vez**: un archivo que alguien haya movido no se
  vuelve a poner;
- solo las horas terminadas después de fijar (o cambiar) la carpeta,
  y ninguna de más de 14 días;
- en el destino nunca se borra ni se sobrescribe nada:
  **Delete after (days)** solo se aplica a la carpeta 24/7; otro
  archivo con el mismo nombre se queda, la copia recibe ` (2)`;
- la copia llega primero con un nombre provisional (`.part`), se
  relee y se compara con el original mediante suma de comprobación
  (SHA-256), y solo entonces recibe su nombre definitivo.

Introduzca la carpeta como **ruta de red**
(`\\servidor\recurso\carpeta`); la página rechaza una letra de unidad
conectada y una carpeta dentro de la carpeta 24/7.  La copia la hace
la misma tarea de Windows **RASTATIME-RecordingCopy** que para las
grabaciones de programas; véase
[Grabación por programa, sección 4](./RECORD_PER_SHOW.md#desde-la-carpeta-de-copia-desde-2026-11-14)
para el registro único.  La línea bajo el campo muestra el último
informe de la tarea; las líneas de la copia 24/7 en
`logs\recording-copy.log` empiezan por `24/7:`.

**Delete the original after the copy** (desactivado por defecto)
elimina una hora (audio y archivo de marcas) de la carpeta 24/7 en
cuanto

- su copia se releyó y resultó idéntica al hacerla,
- el archivo no ha cambiado desde entonces (mismo tamaño y misma hora
  de modificación),
- la hora terminó hace al menos diez minutos, y
- mientras la [exportación para escuchar más tarde](#66-exportación-para-escuchar-más-tarde-a-rastarewind-desde-2026-12-06)
  está activa: RASTAREWIND ya tiene la hora, o esta ha salido de la
  ventana de exportación.

Un archivo copiado antes de 2026-12-06 no lleva suma de comprobación
y nunca se elimina.  La línea bajo la carpeta de copia cuenta también
los originales eliminados.

> **Las grabaciones no forman parte de la [copia de seguridad](./BACKUP.md).**
> Con la eliminación activada, la copia es el único archivo que queda:
> dirija la carpeta de copia a una unidad que tenga su propia copia de
> seguridad o sea redundante.

---

## 6.6 Exportación para escuchar más tarde a RASTAREWIND *(desde 2026-12-06)*

RASTAREWIND es un reproductor de escucha diferida («volver a escuchar»)
en un servidor propio.  Configuración → Máquina local →
**Catch-up Export (RASTAREWIND)** le envía por SFTP cada hora terminada
de la grabación 24/7 - cada tramo terminado si **Split every** (§3.1)
es inferior a 60 minutos.  El envío empieza unos dos minutos después
de que termine el archivo; con la transferencia, suele estar completo
en el servidor unos cinco minutos después de su final.  Lo que se
envía:

- el archivo o los archivos de audio de la hora o del tramo, sin
  cambios;
- un archivo meta por cada archivo de audio (`<nombre>.meta.json`:
  tamaño, suma de comprobación SHA-256, hora de inicio y de fin;
  *desde 2026-12-17* también el inicio y la duración de su tramo,
  `segment_start` y `segment_minutes`);
- el archivo de marcas, reducido: sin direcciones de stream ni nombres
  de line-in;
- un extracto de datos `rastatime-export.json` con el nombre de la
  emisora, los programas (*desde 2026-12-23* con su tipo de programa),
  los episodios y el registro de emisión de la ventana - solo campos
  públicos, sin personas, nombres de inicio de sesión ni rutas del
  servidor;
- con las casillas bajo **Imágenes** *(desde 2026-12-10)*: las imágenes
  de los programas, el logotipo de la emisora y las carátulas de las
  pistas emitidas (véase «Imágenes» más abajo).

Cada archivo llega como `.part` y recibe su nombre definitivo cuando
está completo.  RASTATIME nunca borra nada en el servidor; RASTAREWIND
elimina las horas antiguas por su cuenta.  La interfaz exacta está en
[`docs/integration/RASTAREWIND_EXPORT.md`](../../integration/RASTAREWIND_EXPORT.md).

### Puesta en marcha

1. Pida al operador de RASTAREWIND el servidor SFTP y el puerto, el
   nombre de usuario, la carpeta de entrada y la huella SHA256 de la
   clave de host del servidor.
2. Pulse **Create key pair**.  La página muestra la clave pública (una
   línea `ssh-ed25519 AAAA… rastatime-export`) y su huella.  Envíe esa
   línea al operador de RASTAREWIND.  La clave privada se queda en esta
   máquina (`config\rewind\`, legible solo por SYSTEM y los
   administradores) y no se muestra en ningún sitio.
3. Introduzca los datos del servidor y la huella, elija
   **Window (days)**, marque **Enable** y pulse **Save**.

La línea bajo **Enable** muestra la última ejecución, la última hora
entregada, las horas aún en espera y cuándo se envió por última vez el
extracto de datos, o bien el error de la última ejecución.

| Campo | Significado |
|---|---|
| **SFTP server** / **Port** | nombre de host o dirección IP y puerto SSH (normalmente 22) |
| **User name** | la cuenta SFTP; inicia sesión con el par de claves, no hay contraseña |
| **Inbox folder** | carpeta en el servidor, con `/`; vacía si la cuenta empieza en la carpeta de entrada.  Debe existir; las carpetas de los días se crean dentro |
| **Host key fingerprint** | `SHA256:` seguido de 43 caracteres.  RASTATIME solo se conecta a un servidor con exactamente esta clave; otra clave detiene la exportación y la línea de estado enumera lo que ofreció el servidor |
| **Window (days)** | hoy más este número de días completos anteriores; 1-60, 7 por defecto (un domingo sigue disponible todo el domingo de la semana anterior).  Las horas más antiguas no se envían |
| **Days ahead** | «Días por delante», 0-60, 0 por defecto = desactivado: el extracto de datos incluye también los episodios previstos para el resto del día y este número de días completos siguientes; véase «Los días por delante» más abajo |
| **Upload limit (kbit/s)** | 0 = sin límite; por ejemplo, 4000 con una subida de 10 Mbit/s deja margen para el stream |
| **Key pair** | **Create key pair** / **Replace key pair**.  Sustituir el par de claves bloquea la exportación hasta que la nueva clave pública esté registrada en el servidor |
| **Pictures** | **Send show pictures and the station logo** / **Send track covers**, desactivadas por defecto; véase «Imágenes» más abajo |
| **Statistics** | **Fetch the listening figures (Analytics → Listen Again)**, desactivada por defecto; véase «Cifras de escucha» más abajo |

### Imágenes *(desde 2026-12-10)*

El reproductor de RASTAREWIND puede mostrar la imagen de cada programa
y, en una etapa posterior, la carátula de cada pista emitida.  Dos
casillas bajo **Imágenes** (**Pictures**) deciden qué se envía; ambas
siguen desactivadas hasta que usted las marque:

- **Enviar las imágenes de los programas y el logotipo de la emisora**:
  la imagen asignada a un programa en el calendario y el logotipo de
  Ajustes → General;
- **Enviar las carátulas de las pistas**: la carátula de 512 píxeles de
  cada archivo de la biblioteca emitido en la ventana.  Las carátulas
  son obra de otros: si pueden mostrarse en la web es una cuestión de
  derechos y una decisión de la emisora.

Marque una casilla solo cuando el operador de RASTAREWIND haya
confirmado que la recepción acepta imágenes.  Entonces:

- las imágenes van a una carpeta `images/` en el servidor, justo antes
  del extracto de datos, cada una con su suma de comprobación como
  nombre; el nombre no revela nada del estudio;
- solo se envían JPEG, PNG y WebP de hasta 2 MB; los demás formatos y
  los archivos más grandes o que faltan se omiten, y el programa o la
  pista se quedan sin imagen;
- una imagen se envía una vez; de nuevo, si ha cambiado, si vuelve tras
  una pausa, para un destino nuevo o si desactiva y vuelve a activar su
  casilla;
- la primera entrega de una ventana de 7 días con carátulas ocupa unos
  150 MB; después, unos pocos MB al día (imágenes de los programas y
  logotipo: pocos MB); el **Upload limit** también se aplica a las
  imágenes;
- un problema con las imágenes nunca retiene una hora ni el extracto de
  datos: la línea bajo **Activar** muestra entonces en naranja
  «Imágenes no enviadas: …», y las imágenes llegan con el siguiente
  extracto.  Si no, indica cuántas imágenes nombra el último extracto.

### Cifras de escucha *(desde 2026-12-10)*

RASTAREWIND cuenta las reproducciones de su reproductor y deja los
totales en un archivo `outbox/stats.json` de su servidor: cifras por día
y por episodio con los números que RASTATIME dio a sus programas y
episodios; ni direcciones ni dispositivos.  Con **Statistics** marcada,
la exportación recoge ese archivo al final de la sesión que envía el
extracto de datos, como mucho cada 15 minutos (en la práctica una vez
por hora), y **Analytics → Listen Again** (escucha diferida) muestra las
cifras (véase [Analytics](./ANALYTICS.md) § 8).

- Requiere la exportación activada y la migración de base de datos
  0094; mientras falte la migración, la línea bajo **Activar** lo
  indica.
- Que falte el archivo no es un error: RASTAREWIND solo lo escribe
  mientras cuenta.  La línea bajo **Activar** muestra entonces en
  naranja «Cifras de escucha: no outbox/stats.json on the server»; las
  horas se entregan como siempre.
- Un archivo que RASTATIME no entiende (otro formato u otra versión,
  cifras fuera de sus días) no se acepta; las cifras recogidas antes se
  conservan.
- El archivo abarca los últimos 30 días.  Cada recogida sustituye esos
  días; los más antiguos se quedan en RASTATIME, así que el historial
  supera los 30 días.
- Si no, la línea indica cuándo se recogieron las cifras por última
  vez.

### Los días por delante *(desde 2026-12-22)*

Con **Días por delante** (**Days ahead**) por encima de 0, el extracto de
datos también indica a RASTAREWIND qué episodios están previstos:
programa, inicio, fin y texto del episodio, para el resto del día y ese
número de días completos siguientes.  El reproductor puede decir entonces
cuándo vuelve a emitirse un programa.  No se envía nada más: ni audio ni
nombres de personas.

- 30 es un valor razonable.  RASTAREWIND muestra las fechas en cuanto su
  receptor las admite; un receptor más antiguo ignora la lista, así que
  puede activarla en cualquier momento.
- Un cambio en el calendario (un episodio movido, cancelado o añadido)
  llega con el siguiente extracto: tras el próximo fragmento de
  grabación, como máximo una hora después.
- RASTATIME crea por sí mismo las fechas de los programas repetidos con
  esa antelación, pocos minutos después de guardar.  No hace falta
  recorrer el calendario.
- Los programas que solo tienen fechas por delante también figuran en el
  extracto, con su imagen si **Enviar las imágenes de los programas y el
  logotipo de la emisora** está marcada.
- La línea bajo **Activar** muestra cuántos episodios previstos contenía
  el último extracto y hasta cuándo.  Con 0, la lista desaparece a partir
  del siguiente extracto.

### Tipos de programa *(desde 2026-12-23)*

El extracto de datos indica el tipo de cada programa (Settings →
[Tipos de programa](./SETTINGS.md)), con su código y su etiqueta.  En
RASTAREWIND, una emisora puede nombrar tipos cuyos programas no deben
figurar en la lista de programas del reproductor, por ejemplo las
repeticiones.  Sus episodios siguen entre los días y se pueden escuchar.

- No hay nada que activar.  Un receptor más antiguo ignora los tipos.
- Un cambio (otro tipo para un programa, otra etiqueta) llega con el
  siguiente extracto, como máximo una hora después.
- RASTAREWIND reconoce un tipo por su código o por su etiqueta.  El
  código no cambia cuando usted cambia la etiqueta.  Si cambia el código
  de un tipo nombrado en RASTAREWIND, cámbielo también allí.
- Un programa sin tipo se envía sin tipo y permanece en la lista.

### A tener en cuenta

- La exportación se ejecuta en el servicio **RASTATIME-WORKER**, cada
  minuto, en un hilo propio (las subidas a cba.media no se retrasan).
  Sus líneas en `logs\worker-stdout.log` llevan
  `rastatime_worker.rewind`.
- El primer arranque, y cada ampliación de la ventana, envía lo que la
  carpeta 24/7 todavía conserva de la ventana, empezando por lo más
  antiguo: a 128 kbps, unos 1,4 GB por día.  Fije un **Upload limit**
  si la conexión de subida es pequeña.
- **Delete after (days)** de la grabación 24/7 debe ser como mínimo la
  ventana más uno (o 0 = conservar); de lo contrario, las horas que no
  se pudieron enviar durante una interrupción desaparecen antes de
  poder enviarse; la página muestra un aviso.
- Con **Delete the original after the copy** (sección 6.5) activado,
  una hora permanece en la carpeta 24/7 hasta que RASTAREWIND la tiene,
  o hasta que ha salido de la ventana.
- Cada hora se entrega una vez; las entregas se registran en la base de
  datos.  Un cambio de servidor, puerto, nombre de usuario o carpeta de
  entrada cuenta como un destino nuevo: se vuelve a enviar toda la
  ventana.
- **Split every** por debajo de 60 minutos cambia lo que recibe
  RASTAREWIND: tramos con el nombre `<YYYY-MM-DD HH-MM>` en lugar de
  horas (interfaz revisión g).  Acuérdelo antes con el equipo de
  RASTAREWIND; el cambio en sí se aplica en una hora en punto, ningún
  tramo se recorta.
- Una hora en la que nada empezó ni terminó (un programa o stream que
  la ocupa entera) no tiene archivo de marcas; es normal, el extracto
  de datos la cubre igualmente.  *Desde 2026-12-11*, el extracto de
  datos indica además hasta cuándo cada hora está completa en el
  servidor (`delivered_until`); por eso RASTAREWIND publica una hora así
  pocos minutos después de que termine, en lugar de esperar a la hora
  siguiente.

---

## 7. La exclusión del antivirus es OBLIGATORIA

> ⚠️ La misma advertencia que en [Grabación por programa §3.5](./RECORD_PER_SHOW.md)
> — y aquí importa aún más, porque el grabador 24/7 escribe **de
> forma continua**.

Los antivirus en tiempo real (Bitdefender, Windows Defender, …)
analizan cada escritura en el archivo en crecimiento y pueden
bloquear el codificador lo bastante como para perder audio.
**Añada la carpeta 24/7 a la lista de exclusiones de su
antivirus** antes de activar el grabador.

Si un archivo horario sale corto mientras todo lo demás va
bien, las causas habituales son el análisis antivirus o una
máquina sobrecargada (el «catch-up de latencia» de Liquidsoap
bajo alta carga de CPU/disco puede perder audio de grabación).
El primer archivo tras activar es siempre una hora parcial —
eso es lo esperado.

---

## 8. Planificar el espacio en disco

La grabación 24/7 nunca se detiene; dimensione el disco para el
día entero × la ventana de retención:

| Tasa de bits | 1 hora | 1 día | 1 semana |
|---|---|---|---|
| 128 kbps | ~58 MB | ~1,4 GB | ~9,5 GB |
| 192 kbps *(predet.)* | ~86 MB | ~2,1 GB | ~14 GB |
| 320 kbps | ~145 MB | ~3,4 GB | ~24 GB |

Con **Delete after (days)** definido, la huella está acotada:
aproximadamente `tamaño de un día × días de retención`. Los
archivos de marcas son diminutos (unos pocos KB por hora).

---

## 9. Preguntas frecuentes

### «¿Por qué el primer archivo es más corto que una hora?»

El grabador arranca cuando activa + reinicia, normalmente a
mitad de hora — así que el primer archivo cubre solo el resto
de esa hora (o de ese tramo). Cada archivo siguiente es una hora de
reloj completa (o un tramo completo de la duración fijada en
**Split every**).

### «Tras un reinicio, un archivo se pasa unos segundos de su final»

Después de abrir un archivo, el grabador no empieza otro durante cinco
segundos.  Si el playout reinicia Liquidsoap menos de cinco segundos
antes de un límite, el archivo anterior al límite sigue por eso esos
pocos segundos, y el siguiente empieza otro tanto más tarde (su
archivo de marcas indica cuánto: `audio_start_offset`).  No se pierde
audio y los nombres son correctos.  Hasta el 2026-12-17 esta pausa era
de dos minutos; un archivo de antes puede pasarse hasta dos minutos de
su final.

### «Una hora salió unos minutos corta, ¿es un fallo?»

Casi siempre carga externa, no el grabador: un análisis
antivirus (véase [§7](#7-la-exclusión-del-antivirus-es-obligatoria))
o una máquina sobrecargada que hace que Liquidsoap pierda audio
durante el catch-up de latencia. Una diferencia de 1–3 segundos
es la alineación normal de tramas MP3.

### «¿Puedo grabar en 24/7 y por programa a la vez?»

Sí. Son tomas `output.file` independientes sobre el mismo bus,
escribiendo en carpetas separadas. Ambas funcionan juntas sin
coordinación adicional.

### «¿Captura DJ en directo / webstream / line-in?»

Sí — toma el bus al aire, así que se graba lo que oyen los
oyentes, sea cual sea la fuente. (Las marcas para una toma de
control de DJ-harbor en directo son una limitación conocida de
v1 — el audio se graba igual, el segmento en directo solo puede
no tener su propia marca.)

### «¿Puedo cambiar el formato / tasa de bits más tarde?»

Sí — cámbielo en Configuración y reinicie el servicio de
playout. Los archivos existentes conservan su formato original;
las horas nuevas usan el nuevo ajuste.  **Split every** funciona sin
reinicio y a partir de una hora en punto (§3.1).

---

## A dónde ir después

* [Grabación por programa](./RECORD_PER_SHOW.md) — el grabador
  compañero por programa.
* [Configuración → Máquina local](./LOCAL_MACHINE.md) — donde
  configura ambos grabadores.
* [Streams](./STREAMS.md) — la salida al aire que ambos
  grabadores toman.
* [`docs/operator/BACKUP.md`](../../operator/BACKUP.md) —
  política de retención / copia fuera de la máquina.
* [`docs/integration/RASTAREWIND_EXPORT.md`](../../integration/RASTAREWIND_EXPORT.md) —
  la interfaz de la exportación para escuchar más tarde (sección 6.6).
