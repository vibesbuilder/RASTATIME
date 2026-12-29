# Calendario

> **Dónde está usted en el manual.** Este es uno de los
> capítulos de **Operación de difusión diaria**. Lea
> [Biblioteca](./LIBRARY.md) primero si aún no.

El **Calendario** es donde usted planifica qué sale al
aire. Cada slot de tiempo de aire es:

- Un **programa** que usted ha puesto en el calendario, o
- Tiempo de aire que el [Auto DJ](./AUTO_DJ.md) rellena
  (si está habilitado), o
- El fallback configurado / silencio.

---

## 1. La página Calendario

Calendario → abre la vista semanal por defecto.

### Cambiar de vista

| Botón | Lo que ve |
|---|---|
| **Día** | Un día, filas de horas. Mejor para planificación "qué pasa hoy". |
| **Semana** | Siete días, por defecto. Mejor para planificación de programa semanal. |
| **Mes** | Una cuadrícula mensual. Mejor para vista general "¿está llena la semana de X?". |

Los botones de flecha avanzan por el rango visible. El
botón **Hoy** vuelve al período actual.

Un programa que pasa de la medianoche aparece en dos partes en las
vistas de día y de semana, una en cada día. Ambas partes muestran
el horario completo del programa (p. ej. *23:08 - 0:08*), no la
porción que cae en ese día.

El tamaño de la hora y del nombre en las franjas de programa se fija
para toda la emisora en **Settings → General → Styling → Tamaño de
letra de las franjas de programa en el calendario** (desde el
17/12/2026; 85 % por defecto).

### Exportar la vista como PDF (desde el 21/11/2026)

El botón de exportar a la izquierda de *Día / Semana / Mes* (una hoja
con una flecha, información sobre herramientas *Exportar la vista
actual como PDF*) ofrece dos diseños.  Cada uno abre un pequeño
diálogo y luego **Exportar** guarda el PDF (A4):

| Diseño | Diálogo | Contenido |
|---|---|---|
| **Lista** | *Orientación* (*Horizontal* / *Vertical*) y *Período*: un **Día** o la **Semana** alrededor de una *Fecha*, o un **Período libre** *Desde* - *Hasta* (como máximo 92 días) | una página por día: hora de inicio - fin y el programa, con el color del programa |
| **Calendario** (vistas de día y de semana) | *Orientación* | el día o la semana en pantalla como cuadrícula horaria: la semana con siete días en una página, el día en columnas de seis horas (horizontal) u ocho horas (vertical) |

Los campos de fecha empiezan con el período en pantalla, así que
**Exportar** sin cambios da la vista que está mirando.  La semana sigue
el inicio de semana de la emisora (Settings → General).  La lista no
necesita estar en pantalla: lee los programas de cualquier período.  El
diálogo recuerda la última orientación en este navegador.

Las horas son la hora de la emisora; el nombre del archivo indica el
diseño y las fechas (p. ej. `calendar-list-2026-11-21.pdf`).  En la
cuadrícula de la semana, los programas de menos de unos 20 minutos
(horizontal) o 15 minutos (vertical) son una línea de color sin texto,
como en pantalla; la cuadrícula del día tiene sitio para una línea de
texto incluso para un boletín de noticias corto.  El PDF se crea en su
navegador - no se envía nada al servidor.

### Qué significan los colores

Cada programa lleva su propio color de fondo y color de
texto (establecidos en el formulario de edición del
programa). Use esto para distinguir programas recurrentes
de puntuales, resaltar programas por género, o marcar
programación especial.

### La barra de relleno por programa

Dentro de cada bloque de programa hay una barra horizontal
delgada en la parte inferior. Muestra el **nivel de
relleno**.

| Barra | Significado |
|---|---|
| (vacía) | 0 % planificado |
| Media llena | ~50 % planificado |
| Llena | 100 % — cada segundo tiene contenido |
| Punta roja sólida | Sobre 100 % — items habrían sobrepasado el slot y fueron recortados |

> **Consejo del operador.** La barra de relleno se
> actualiza automáticamente cada 60 segundos, por lo que
> cuando una
> [Autoloading Playlist](./AUTOLOADING_PLAYLISTS.md)
> construye un programa en segundo plano, puede ver la
> barra moverse de vacía a llena sin recargar la página.
> Antes de 2026-05-20 tenía que recargar manualmente;
> corregido en commit 9484db6.

> **Cómo funciona bajo el capó.** El porcentaje de la
> barra es `cc_show_instances.time_filled / (ends_at −
> starts_at)` × 100, obtenido vía el endpoint JSON
> `/Schedule/event-feed`. La actualización de 60 s es
> `setInterval(refetchEvents, 60_000)` en
> `full-calendar-functions.js`, protegida por
> `$cal.is(":visible")`.

> Desde 2026-10-06 `time_filled` es la longitud dispuesta (del inicio
> del programa al final de la última fila, solapamientos de crossfade
> incluidos): un programa que la barra muestra lleno lo está de verdad.

### Marcas de aviso en episodios pasados (desde 2026-12-20)

La marca roja «Show is empty» y la marca amarilla «Show is partially
filled» son avisos de planificación.  Un episodio terminado se juzga
por el historial de emisión: si en él se emitió algo, no muestra
ninguna de las dos marcas, tampoco cuando una pista emitida se borró
después de la biblioteca (borrar un archivo lo quita del contenido
programado de todos los episodios, también de los pasados; el
historial conserva la entrada).  Un episodio terminado en el que no se
emitió nada conserva la marca roja.

---

## 2. Crear un programa

Dos rutas:

### 2.1 Desde la cuadrícula del calendario

Haga clic en cualquier celda vacía del calendario.

### 2.2 Desde la barra de herramientas

Calendario → **+ Nuevo programa** arriba a la derecha de
la página.

### El formulario Nuevo programa

El formulario se divide en secciones plegables. **Qué** y
**Cuándo** son obligatorios.

| Sección | Propósito |
|---|---|
| **Plantillas** | Pre-rellenar el formulario desde una [Plantilla de programa](./SHOW_TEMPLATES.md) guardada. |
| **Qué** | Nombre, URL, género, descripción, presentadores, colores, imagen del programa. |
| *Campos obligatorios* | Los campos con asterisco deben estar rellenados antes de poder guardar el programa (desde el 2026-12-16): siempre el **Nombre**, que no puede quedarse en *Show sin nombre*, y los campos elegidos en Ajustes → [General](./SETTINGS.md#añadireditar-programa-desde-el-2026-12-16) → *Añadir/editar programa* (URL, género, tipo de programa, categoría, descripción).  Un valor que falta se indica bajo su campo al guardar.  Editar episodio no se ve afectado: allí los campos del programa son de solo lectura.  Desde el 2026-12-20 *Categoría* no es obligatoria para un programa cuyo tipo tiene **Elección de categoría obligatoria** desmarcada (Settings → Show Types); el asterisco sigue al tipo elegido. |
| **Cuándo** | Fecha / hora de inicio, duración, fecha de fin, repeticiones, **¿Permitir inicio diferido?** (dejar que este programa empiece tarde cuando el anterior se sobrepasó — vea [Inicio diferido de programa](./DELAYED_START.md)). |
| **Entrada Live Stream** | Permitir a presentadores remotos tomar el programa vía Show DJ. |
| **Grabación** | Marcar para grabar la salida al aire del programa. Vea [Grabación por programa](./RECORD_PER_SHOW.md).  Desde el 2026-12-16 un tipo de programa puede marcar **Grabar este programa** por usted (vea *Tipo de programa*); como un clic a mano, eso desmarca **Enlace**. |
| **Género** / **Categoría** | Texto libre; ambos ofrecen como sugerencias los valores que ya usan otros programas (una grafía distinta forma igualmente su propio grupo, así que elija una sugerencia cuando alguna encaje).  La categoría existe desde el 2026-11-10 (aparece en cuanto se ha ejecutado la migración de base de datos 0082).  Analytics → [Minutos de programa](./ANALYTICS.md) evalúa los minutos por género, por categoría y por género y categoría.  Cuando el programa ha terminado, Editar programa ya no se ofrece: la categoría se cambia entonces en Extras → Categoría (desde el 2026-12-02). |
| **Tipo de programa** | Uno de los tipos de programa en Ajustes → [Tipos de programa](./SETTINGS.md) (desde el 2026-11-16; aparece en cuanto se ejecuta la migración de base de datos 0088).  Analytics → [Programme Minutes](./ANALYTICS.md) suma los minutos por tipo de programa y cuenta el programa como repetición cuando su tipo está marcado *Cuenta como repetición*.  Desde el 2026-11-24 un tipo con colores rellena *Color de fondo* y *Color del texto* (Estilo) al elegirlo; puede seguir cambiándolos.  Desde el 2026-12-16 un tipo también puede marcar **Producción propia** y **Grabar este programa** al elegirlo (Ajustes → [Tipos de programa](./SETTINGS.md), tras la migración de base de datos 0095).  Solo lo hace una elección a mano: elegir otro tipo no desmarca nada, y abrir Editar programa o aplicar una plantilla no cambia ninguna casilla. |
| **Own production** (producción propia) | Marcar en las producciones propias de la emisora: los minutos emitidos del programa cuentan en Analytics → [Minutos de programa](./ANALYTICS.md), sus personas en Analytics → Participantes (desde 2026-11-03).  Está en la sección **Qué** (*What* en la interfaz); el icono de ayuda junto a la casilla la explica en breve.  Cuando el programa ha terminado: Extras → Participantes (desde el 2026-12-02).  Un tipo de programa puede marcarla por usted (desde el 2026-12-16, vea *Tipo de programa*). |
| **Host names** (nombres de los presentadores) | Aparece con **Hosts involved** mientras **Own production** está marcada (desde 2026-11-24, tras la migración de base de datos 0089): los nombres de los presentadores que participan en cada episodio. Elija un nombre de las sugerencias o escriba uno nuevo y pulse Intro; la × quita un nombre. Un nombre corresponde a una persona: quien presenta varios programas cuenta **una vez** en Analytics → [Participantes](./ANALYTICS.md). Con nombres, **Hosts involved** muestra su número y no se puede escribir. Nombres y número se guardan en las plantillas; Editar episodio muestra los nombres solo para lectura. Todos los nombres: Analytics → Participantes → **Host Names**. |
| **Hosts involved** (presentadores) | Aparece debajo de **Own production** en cuanto se marca (desde 2026-11-04; *Number of involved people* hasta el 2026-11-07): cuántos presentadores participan en cada episodio, 0-999. Cuenta una vez al año en Analytics → [Participantes](./ANALYTICS.md), sin importar cuántos episodios se emitieron; los invitados de un solo episodio se introducen en Extras → Participantes (**Guests involved**) y se suman. Quitar la casilla conserva el número; solo deja de contar. Con **Host names** (desde 2026-11-24) el campo cuenta los nombres.  Cuando el programa ha terminado: Extras → Participantes (desde el 2026-12-02). |
| **Autoloading Playlist** | Adjuntar una playlist para rellenar cada episodio automáticamente. |
| **Quién** | Presentadores adicionales. |
| **Archivo** | Productor, cuenta de CBA, valores de cba.media y archivo automático del programa (de solo lectura en Editar episodio desde el 2026-11-04). Véase [Archivo](./ARCHIVING.md). Desde el 2026-11-03. |
| **Estilo** | Color de fondo, color de texto, imagen de programa. |

### Por qué el formulario rechaza su guardado

| Error | Causa |
|---|---|
| "Cannot schedule overlapping shows." | Otro programa ya ocupa parte del slot. Desde el 2026-12-10, una segunda línea indica el conflicto: fecha y horas del episodio, el programa que estorba y sus horas. |
| "Start time must be in the future." | Programas puntuales deben empezar al menos 1 minuto desde ahora. |
| "End time must be after start time." | Auto-explicativo. |
| "You are not allowed to schedule show *X*." | Intentó planificar contenido en un programa del que no es presentador. Los DJ planifican en los programas que presentan; los Program Managers y los Admins en todos. |

---

## 3. Editar un programa existente

Haga clic en el programa → menú contextual → elija una
acción.

### Menú de acción

| Acción | Efecto | Disponible cuando |
|---|---|---|
| **Planificar pistas** | Abrir el show-builder. | Siempre |
| **Aplicar plantilla** | Aplicar una [Plantilla de programa](./SHOW_TEMPLATES.md). | Programas futuros solamente |
| **Guardar como plantilla** | Guardar la configuración actual como nueva plantilla. | Siempre |
| **Ver** | Vista de solo lectura de los metadatos + programación del programa. *Start* y *Length* de cada fila son la fila de programación tal como queda colocada (Length = cue-out menos cue-in, como en el show builder; desde el 2026-10-23); los totales de abajo son la longitud colocada del contenido (con puntos de cue y solapes de crossfade) frente a la duración del programa. | Siempre |
| **Extras → Teasers** | Desde 2026-11-10 en el submenú **Extras** (junto con Archivar en línea, Participantes y, desde el 2026-12-02, Categoría).  Los jingles que anuncian este programa: cambiar tipos, desvincular, vincular más; véase [Automatización de teasers](./TEASERS.md). Desde 2026-10-16. | Admin / PM |
| **Extras → Archivar en línea** | Título, teaser, descripción e imagen de este episodio, antes o después de emitirse, y «Archivar en línea ahora» en cba.media; véase [Archivo](./ARCHIVING.md). Desde el 2026-11-03 (primero llamado *Episodio...*). | Admin / PM / presentadores del programa (archivar: Admin / PM) |
| **Extras → Participantes** | Dos partes.  **El programa (todos los episodios)**: **Own production**, **Host names** y **Hosts involved**, los mismos valores que en Editar programa → Qué, aquí también para un programa que ya terminó (desde el 2026-12-02); los nombres y los presentadores aparecen mientras Own production está marcada.  Pertenecen al programa: un cambio se aplica a todos sus episodios, también a los pasados, y a los informes de cada año.  **Este episodio**: los invitados de este episodio (**Invitados**, Guests involved, 0-999), contados además de los presentadores del programa en Analytics → [Participantes](./ANALYTICS.md).  Desde el 2026-11-10 (antes los invitados formaban parte de Archivar en línea). | Admin / PM / presentadores del programa (los valores del programa: Admin / PM; los presentadores los ven en solo lectura) |
| **Extras → Categoría** | La categoría del programa (texto libre con las categorías en uso como sugerencias, como en Editar programa), también para un programa que ya terminó, cuando Editar programa ya no se ofrece (desde el 2026-12-02).  Pertenece al programa: un cambio se aplica a todos sus episodios, también a los pasados, y a Analytics → [Minutos de programa](./ANALYTICS.md) de cada año. | Admin / PM |
| **Editar → Editar episodio** | Editar solo este episodio de un programa recurrente. Un episodio editado así ofrece solo **Editar episodio**. | Programas recurrentes solamente |
| **Editar → Editar programa** | Editar la definición de programa. Un programa no recurrente muestra **Editar programa** directamente. | Programas futuros o actuales |
| **Cancelar programa** | Terminar el programa *ahora*. | Programa actual solamente |
| **Eliminar** | Retirar un programa no recurrente. | Programas no recurrentes, futuros solamente |
| **Eliminar → Eliminar episodio** | Retirar solo este episodio de un programa recurrente. Un episodio editado ofrece solo **Eliminar episodio**. | Programas recurrentes, futuros solamente |
| **Eliminar → Eliminar episodio y todos los siguientes** | Retirar este episodio y todos los siguientes; la serie termina antes de él. | Programas recurrentes, futuros solamente |
| **Vaciar planning** | Borrar el contenido planificado pero mantener el slot vacío. | Programas futuros solamente |

> **Por qué "Editar programa" vs "Editar episodio".** Un
> programa semanal es una *definición* con muchos
> *episodios*. Editar la definición cambia cada episodio
> futuro. Editar un solo episodio crea una anulación
> por episodio.
> (*Editar episodio* / *Eliminar episodio* se llamaban *Edit Instance* /
> *Delete Instance* hasta 2026-11-10.)

### Los cambios rigen a partir del episodio editado (desde el 2026-12-29)

**Editar programa**, abierto desde un episodio de un programa
recurrente, pone la fecha de ese episodio como fecha de inicio, a la hora
de la serie; una línea debajo de la fecha dice lo que eso significa.  Lo
que usted cambia en **Cuándo** y **Repetición** - fecha, hora, duración,
días de la semana, tipo de repetición, meses - rige **a partir de esa
fecha de inicio**:

- **Los episodios futuros anteriores a la fecha de inicio se quedan como
  están.**  No se eliminan ni se mueven, y la comprobación de
  solapamientos no mira sus fechas.  Siguen siendo episodios del
  programa - el nombre, los presentadores, el color y los demás valores
  del programa siguen valiendo para ellos -, pero los cambios posteriores
  de fecha, hora o repetición ya no los alcanzan.  Cambie o retire un
  episodio así por separado con **Editar episodio** o **Eliminar
  episodio**.
- **Los episodios desde la fecha de inicio adoptan el cambio.**  Si el
  ritmo sigue igual (mismos días de la semana y mismo tipo de repetición,
  fecha de inicio en una fecha de la serie), se actualizan; el contenido
  planificado en ellos se mueve con una nueva hora de inicio.  Con otro
  tipo de repetición u otro día de la semana, o con una fecha de inicio
  que no es una fecha de la serie, se eliminan y se crean de nuevo desde
  la fecha de inicio, según las dos reglas de la sección siguiente.
- **Nada cambiado en Cuándo y Repetición** - por ejemplo, solo la
  descripción o los presentadores - no es un cambio de la serie; no
  importa entonces desde qué episodio abrió usted el diálogo.
- Para cambiar toda la serie futura, abra **Editar programa** desde su
  próximo episodio, o devuelva la fecha de inicio a ese episodio.

Ejemplo: un programa cada 2 semanas debe durar 15 minutos más a partir
del 13 de enero, y el 30 de diciembre le sigue directamente otro
programa.  Abra **Editar programa** desde el episodio del 13 de enero y
cambie la hora de fin: el episodio del 30 de diciembre conserva su
duración, cada episodio desde el 13 de enero recibe la nueva.

No incluido: mover o alargar un episodio con el ratón en el calendario
(como antes, eso afecta solo a ese episodio) y activar o desactivar la
**repetición** (como antes, eso reconstruye el programa).

Hasta el 2026-12-29, una fecha de inicio posterior significaba "la serie
empieza más tarde": los episodios futuros anteriores a ella se
eliminaban.

### Episodios eliminados al editar el programa (desde el 2026-12-10)

Algunos cambios en **Editar programa** eliminan los episodios futuros
desde la fecha de inicio y los crean de nuevo: una **fecha de inicio**
que no es una fecha de la serie en un programa que se repite cada 2, 3 o
4 semanas o cada mes, otro **tipo de repetición**, y activar o desactivar
la **repetición** (que afecta a todos los episodios futuros).  Para un
cambio así rigen dos reglas:

- **Se comprueba cada fecha.**  Si un episodio nuevo se solapara con
  otro programa, el formulario lo rechaza con "Cannot schedule
  overlapping shows" e indica la fecha, también en un día en el que
  usted había eliminado el episodio (por ejemplo, para dejar sitio a un
  programa especial).  Mueva primero la fecha de inicio o el programa
  especial.
- **Los episodios eliminados siguen eliminados.**  Un episodio retirado
  con **Eliminar → Eliminar episodio** vuelve a quedar eliminado en la
  misma fecha después de guardar; tampoco regresa en un hueco libre.

Si el primer episodio del programa ya pasó, el diálogo pone como fecha
de inicio un episodio de la serie, a la hora de la serie - el episodio
desde el que usted lo abrió (véase arriba), si no el siguiente, y no un
episodio puntual o desplazado del mismo programa (desde el 2026-12-10).
Si deja esa fecha sin cambiar, no cuenta como nueva fecha
de inicio: los episodios se actualizan.  Antes, guardar un programa que
se repite cada 2, 3 o 4 semanas o cada mes creaba de nuevo en ese caso
todos sus episodios futuros, y el contenido planificado se perdía.

Un programa que se repite **cada mes según el día de la semana** (por
ejemplo, cada 4.º jueves) ya no crea de nuevo sus episodios al guardarlo
sin nueva fecha de inicio (desde el 2026-12-10): los episodios se
actualizan, los episodios eliminados y el contenido planificado se
conservan.  Antes, cada vez que se guardaba se eliminaban y se creaban de
nuevo todos los episodios futuros de un programa así, y los episodios
eliminados volvían.

Hasta el 2026-12-10, un cambio así podía devolver un episodio eliminado
encima de otro programa: la comprobación se saltaba la fecha por el
episodio eliminado y al guardar se creaba el episodio de nuevo.

### Lo que "Editar episodio" no puede hacer

- No puede aplicar una Plantilla de programa. RASTATIME
  2026-05-19 suprime la sección Plantillas en el
  formulario Editar episodio.
- No puede cambiar el inicio/fin del episodio fuera
  del patrón de repetición del programa padre.
- No puede cambiar la sección **Archivo**: muestra los valores
  del programa de solo lectura (desde 2026-11-04).  La
  descripción y la imagen de este episodio se editan en
  **Extras → Archivar en línea**, sus invitados en **Extras →
  Participantes**.

---

### Lo que «Editar episodio» puede cambiar desde 2026-11-03: la carga automática

La sección **Autoloading Playlist** del formulario del episodio es
editable.  **Use the show's autoloading settings** (marcado por
defecto) mantiene el episodio con la lista, intro, outro y repetición
del programa.  Desmárquelo y los campos de abajo se aplican solo a este
episodio: otra lista, ninguna carga automática, otra intro u outro.
**Repeat of show** sigue siendo un ajuste del programa.

La regla **«solo antes del relleno»**: la construcción de la carga
automática se ejecuta una hora antes del inicio, aproximadamente.  Una
vez relleno el episodio, la sección muestra una nota y ya no se puede
cambiar; vacíe el episodio en el Show Builder y se rellena de nuevo con
los ajustes actuales.

---

## 4. Programas recurrentes

Un programa recurrente es una definición con muchos
episodios materializados eagerly hasta un horizonte
configurable (~3 meses por defecto).

### Crear un programa recurrente

En la sección **Cuándo**, marque **Se repite**. Tres
sub-campos aparecen:

| Campo | Significado |
|---|---|
| **Tipo de repetición** | Semanal / Quincenal / Trisemanal / Mensual. |
| **Seleccionar meses** (desde 2026-10-14) | Solo en repetición mensual: marque los meses en que se emite el programa, los doce por defecto. Desmarque julio y agosto para una pausa de verano, o conserve un mes de cada tres para un programa trimestral. Se combina con *Repeat By* (día del mes / día de la semana). Desmarcar un mes en un programa existente elimina sus episodios futuros de ese mes. |
| **Días** | Qué días de la semana. |
| **Fecha de fin** | Opcional. |

### Editar un programa recurrente

- **Editar programa** cambia la definición: cada episodio
  futuro toma el cambio.
- **Editar episodio** crea una anulación
  por episodio.
- **Eliminar episodio** retira solo ese episodio.
- **Eliminar episodio y todos los siguientes** retira ese episodio y
  todos los episodios siguientes de la serie.
- **Deshacer tras eliminar** (desde 2026-10-28): una eliminación
  desde el menú del calendario no llega al servidor de inmediato.
  El programa desaparece del calendario y un aviso al pie de la
  página cuenta diez segundos hacia atrás con el enlace
  **Deshacer**. Un clic lo devuelve intacto; si la cuenta llega a
  cero, la eliminación se ejecuta como antes. Cerrar la página
  dentro de esos diez segundos envía la eliminación de todos
  modos. *Cancelar programa* para el programa en antena no se
  retrasa y actúa al instante, como siempre.

> **Cómo funciona bajo el capó.** Programas recurrentes
> escriben una fila `cc_show` + una fila `cc_show_days`
> por día de repetición + filas `cc_show_instances` para
> cada episodio materializado.

---

### Repetición de otro programa (desde 2026-10-18)

> **Desde el 2026-11-16 ya no cuenta.**  Este ajuste solo copia contenido.
> Que un programa cuente como repetición en Analytics → Programme Minutes
> depende de su **tipo de programa** (*Cuenta como repetición*) - igual para
> People Involved y el archivado CBA automático.

Muchos programas se emiten una vez y se repiten una vez, otro día o
en otra semana.  Abra el formulario **Edit Show** de la repetición,
sección **Repetición** (justo encima de Autoloading Playlist), y
elija el original en **Repetición
del programa**.  Desde entonces cada episodio de la repetición se
rellena automáticamente:

- **Qué programas ofrece la lista** *(desde 2026-10-27)*: todo
  programa que aún está por venir o en antena, y un programa ya
  emitido (en los últimos 60 días) solo si su último episodio se
  puede repetir completa: solo pistas, o su grabación está importada.
  Un programa en directo pasado sin grabación no se ofrece: elija el
  original antes de que se emita.  Una fuente ya guardada sigue
  seleccionable.
- **Cuándo**: poco antes de que empiece la repetición (alrededor de
  una hora, la misma antelación que la carga automática), no al final
  del original; así se trasladan las correcciones hechas al original
  tras su emisión.
- **Qué**: el contenido del **último episodio terminado** del
  original: archivos y retransmisiones en su orden con los puntos de
  cue y fundidos emitidos, jingles incluidos.  La lista de carga
  automática rellena después el tiempo restante.
- **Entradas en vivo y webstreams** *(desde 2026-10-20, webstreams desde
  2026-10-21)*: si el original se graba y
  **Copiar las grabaciones de programas a la biblioteca** está activo
  (Ajustes → Máquina local → Show Recording), cada fila line-in o webstream del
  original se sustituye por el fragmento correspondiente de su
  grabación: los puntos cue de entrada y salida son los desplazamientos
  de la fila respecto al inicio del programa, así que la repetición
  reproduce exactamente lo que salió en directo entre las pistas.  Un
  original sin filas (programa puramente en vivo) se repite solo desde
  la grabación.  El relleno espera a que se importe la grabación, pero
  no más allá de cinco minutos antes del inicio de la repetición; sin
  grabación, un webstream se copia como fila en vivo y un line-in queda
  fuera, como antes.  La grabación
  está protegida contra el borrado mientras una repetición pendiente la
  necesite.
- **Si el original aún no se ha emitido** (primera semana, episodio
  cancelado): la repetición se deja a su lista de carga automática.
- **Duración**: una repetición más corta se corta al final como
  cualquier programa sobrecargado; una más larga la completa su lista
  de carga automática.
- **Cadenas** permitidas (C repite B, B repite A); un bucle se
  rechaza al guardar.  «Repetición del programa» no se puede combinar
  con **Link**.
- **Borrar una pista** que emitió el original se rechaza mientras una
  repetición la espera («todavía se necesita para la repetición ...
  del ...»).  Un archivo desaparecido del disco fuera de RASTATIME se
  omite y se cuenta.

En el calendario una repetición lleva un **icono de repetición**
(dos flechas, desde 2026-10-21) en lugar de la marca roja «vacío» o
«parcialmente lleno», como el reloj de un programa con carga
automática: se rellena sola; al pasar el ratón sobre el icono aparece
el nombre del original.

**View Show** en una repetición rellenada dice «Repetición del
programa A del <fecha> a las <hora>» y, si se omitieron filas,
cuántas.  Un episodio que ya tiene contenido (rellenado a mano)
nunca se sobrescribe.  Los programas en vivo grabados aún no se
pueden repetir así (etapa 2, véase BACKLOG).

## 5. Arrastrar y soltar

### 5.1 Mover un programa

Haga clic y arrastre cualquier bloque de programa futuro a
una hora / día diferente. El programa se ajusta al intervalo de
cuadrícula elegido en el desplegable arriba a la izquierda de la
cuadrícula horaria (1, 5, 10, 15, 30 o 60 minutos; 10 minutos
mientras no elija otro, guardado por usuario).

### 5.2 Redimensionar un programa

Pase sobre el borde inferior de un programa; el cursor se
convierte en una doble flecha. Arrastre hacia abajo para
alargar, hacia arriba para acortar.

### Lo que no puede arrastrarse

- Programas pasados.
- El programa actualmente al aire (use **Cancelar
  programa** en su lugar).
- Cualquier programa, a menos que sea Program Manager o
  Admin (los DJ no mueven ni redimensionan programas).

---

## 6. El menú contextual del calendario

Clic derecho en cualquier programa:

| Grupo | Items |
|---|---|
| Contenido | Planificar pistas, Vaciar planning |
| Edición | Editar episodio, Editar programa, Aplicar plantilla, Guardar como plantilla |
| Ciclo de vida | Cancelar programa, Eliminar (programas no recurrentes), Eliminar episodio, Eliminar episodio y todos los siguientes |
| Info | Ver programa, Ver archivo grabado |
| Extras | Teasers, Archivar en línea, Participantes, Categoría |

---

## 7. La línea de ahora

Una línea roja delgada cruza el calendario a la hora
actual. La línea se actualiza cada minuto.

> **Consejo del operador.** Si está depurando "por qué el
> programa equivocado está reproduciendo ahora" — alinee la
> línea de ahora contra el calendario.

---

## 8. Operaciones masivas

Calendario → menú desplegable **Acciones masivas**:

| Acción | Efecto |
|---|---|
| **Aplicar plantilla a programas seleccionados** | Marque múltiples programas futuros. |
| **Eliminar programas seleccionados** | Eliminar cada programa seleccionado. |

---

## 9. Preguntas frecuentes

### "Planifiqué un programa pero nada se reproduce a la hora de inicio."

Tres posibilidades:
1. El programa está vacío (barra de relleno muestra 0 %).
2. El programa tiene una autoloading playlist vacía.
3. El servicio **RASTATIME-PLAYOUT** no está corriendo.

### "¿Puede un programa contener otro programa?"

No. Los programas son planos.

### "¿Pueden dos programas solaparse si son diferentes DJs?"

No. La regla de "no solapamiento" es a nivel emisora
porque solo hay una salida.

### "¿Cuál es la duración máxima de programa?"

Técnicamente 24 horas. Operativamente debería dividir
cualquier cosa de más de unas pocas horas en múltiples
programas.

### "¿Qué pasa la noche del cambio de hora?"

Los programas se definen en hora local y se quedan en su hora local:
un programa a las 08:00 se emite a las 08:00 antes y después del
cambio.  Un programa que cruza el cambio termina a su hora local de
fin: «22:00 durante 8 horas» termina a las 06:00 la noche de otoño
(nueve horas reales, la carga automática rellena la hora extra) y a las
06:00 la noche de primavera (siete horas reales).  No hay hueco ni
solapamiento con el programa siguiente.  Dentro de la hora de
transición (02:00–03:00): un programa cuya hora de fin no existe en
primavera termina una hora más tarde; un programa que cae por completo
en la hora saltada conserva su duración; una hora de fin que ocurre dos
veces en otoño se toma en su primera aparición.  Desde 2026-10-16;
antes, un programa que cruzaba el cambio terminaba una hora antes
(otoño) o una hora después (primavera).

### "¿Puedo importar / exportar el calendario como ICS?"

Sí — export ICS de solo lectura en
`/Calendar/ics/format/ics`. Import no está soportado.

---

## A dónde ir después

* [Plantillas de programa](./SHOW_TEMPLATES.md) — dejar
  de escribir la misma configuración cada semana.
* [Autoloading Playlists](./AUTOLOADING_PLAYLISTS.md) —
  dejar que los programas se rellenen solos.
* [Auto DJ](./AUTO_DJ.md) — dejar que el sistema rellene
  los huecos de calendario.
* [Grabación por programa](./RECORD_PER_SHOW.md) —
  capturar lo que estuvo al aire en un archivo.
