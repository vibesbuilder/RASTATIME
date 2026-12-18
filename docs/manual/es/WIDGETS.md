# Widgets públicos integrables

> **Dónde está usted en el manual.** Este capítulo cubre
> los widgets listos-para-usar que un sitio web externo
> (su página de inicio pública de la emisora, un sitio
> socio, una pantalla informativa) puede integrar mediante
> un simple `<iframe>`. Los widgets extraen los datos en
> vivo de RASTATIME y no requieren inicio de sesión —
> están diseñados para ser visibles públicamente.  Las
> páginas **Widgets** de RASTATIME (códigos de
> integración, ajustes de los widgets) son para Program
> Managers y Admins; los invitados y los DJ no ven el menú
> (desde el 25/10/2026).

RASTATIME entrega una pequeña familia de widgets HTML que
los sitios externos pueden integrar para mostrar lo que
está al aire, lo que viene a continuación, el programa
semanal, etc. Cada widget es una URL de iframe autónoma
que usted inserta en el HTML de su página de inicio.

Este capítulo es la referencia del operador: qué widgets
existen, qué parámetros URL aceptan y cómo integrarlos en
un sitio externo.

---

## 1. La familia de widgets

| Widget | URL | Propósito |
|---|---|---|
| **Reproduciéndose ahora — Programa** | `/embed/now-playing-show` | Widget de texto de dos líneas. Nombre del programa actual + duración restante; nombre del próximo programa + horas de inicio-fin. |
| **Reproduciéndose ahora — Pista** | `/embed/now-playing-track` | Widget de texto de dos líneas. Pista actual "Artista - Título" + duración restante; próxima pista + horas de inicio-fin. |
| **Next Shows** | `/embed/next-shows` | Widget de lista. Título del programa + lista cronológica de los próximos episodios de un programa recurrente. |
| **Latest Shows** | `/embed/latest-shows` | Widget de lista. Título del programa + lista crono-inversa de los últimos episodios pasados de un programa recurrente. |
| **On Air Today** | `/embed/on-air-today` | Widget de cuadrícula diaria. Banda de cabecera + programa actual + próximos del día, cada línea "HH:MM – HH:MM   Nombre (enlace)". |
| **Weekly Schedule** | `/embed/weekly-program` | Widget de pestañas de siete días. Cabecera con ◀ / ▶ navegación semanal + etiqueta de rango de fechas; pestañas de día; lista de filas por pestaña con HH:MM – HH:MM + nombre del programa (enlace). Imagen de fondo opcional vía `?bg=URL`. |
| **Multi-View Schedule** | `/embed/multi-view-schedule` | Widget calendario basado en FullCalendar 6 (alojado localmente). Vistas Day / 2-Day / Week conmutables vía botones in-widget o `?view=`. Slots de programa coloreados desde `cc_show.background_color`. Clic → modal con descripción + botón URL. Auto-scroll a la línea now. |
| **Historial de pistas** | `/embed/track-history` | Registro de reproducción de pistas (últimos 7 días). Date-picker HTML5 + time-picker + botón Now + dropdown pagesize (10/20/50/100). Filas "HH:MM - HH:MM Artista - Título"; clic → modal con contexto de programa + enlace URL. Botón Load-more con tope duro a 1000 filas. |
| **Reproductor de stream** | `/embed/player` | Botón de escucha en directo con líneas now-playing / next y control de volumen. Layouts tarjeta y barra inferior a ancho completo. Elige el primer stream decodificable por el navegador y cae al siguiente si uno falla. |
| **Song Request** | `/embed/song-request` | Widget de peticiones para oyentes: un campo de búsqueda sobre todo el pool de peticiones, la lista de sus primeras 500 canciones y un botón de petición por canción. Configuración y programas de peticiones: [Song Requests](./SONG_REQUESTS.md). |

Más widgets están planificados (vea [BACKLOG.md](../../../BACKLOG.md)).

**Idioma.**  Desde el 25/10/2026 todos los widgets usan el
**idioma de la emisora** (Ajustes → General → Idioma por defecto),
no el del navegador del visitante: fechas, nombres de los meses y
de los días de la semana y sus abreviaturas, el orden de la fecha y
los botones (Today, Day / 2 Days / Week).  Solo los selectores de
fecha y hora del widget Track History los dibuja el propio
navegador y mantienen el formato del visitante.  Un idioma de
emisora cambiado aparece en la siguiente carga del widget (como
muy tarde tras el tiempo `cache`).

---

## Altura automática (desde el 2026-11-12)

Un iframe necesita una altura, y una altura fija nunca encaja en todas
las pantallas: en un móvil las filas se parten y la parte inferior se
corta, un día con muchos programas no cabe, y `?limit=` o las carátulas
hacen un widget más alto que su marco.  Por eso cada código de embebido
de las páginas **Widgets** tiene una segunda línea:

```html
<iframe src="https://su-emisora.example/embed/weekly-program"
        width="100%" height="670" frameborder="0"
        scrolling="no" style="border: 0; background: transparent; max-width: 670px;">
</iframe>
<script src="https://su-emisora.example/embed/widgets.js" async=""></script>
```

La misma línea permite que los widgets con `theme=auto` tomen el claro u oscuro de la página detrás de ellos (sección 11).

Con la línea script, el widget comunica a la página la altura de su
contenido y el iframe la sigue, también cuando el contenido cambia
(otra pestaña de día, **Load more**, una lista más larga, una pantalla
más estrecha).  Sin la línea, el iframe conserva la `height` del
código, exactamente como antes; esa altura sigue siendo también la
alternativa para visitantes sin JavaScript.

- **Basta una vez por página.**  El script encuentra cada iframe de
  widget de su host RASTATIME en la página, incluidos los códigos
  antiguos sin la línea: conservan su ancho y reciben la altura
  automática.  Incluirla varias veces no hace daño.
- **Ancho:** `width="100%"` con un `max-width` permite que el widget
  siga una pantalla estrecha; los códigos de embebido usan esta forma
  desde el 2026-11-12.
- **Por widget:**

  | Widget | Altura con la línea script |
  |---|---|
  | Now Playing, Next / Latest Shows, On Air Today, tarjeta Player, Song Request | tan alto como el contenido |
  | Weekly Schedule | el día elegido completo, sin barra de desplazamiento propia (antes: una caja de 520 px) |
  | Multi-View Schedule | el 80 % de la altura de ventana del visitante (400 a 1000 px): una cuadrícula horaria mide 24 horas, las horas se desplazan dentro como antes |
  | Track History | cada fila cargada; **Load more** lo hace más alto |
  | Barra Player | conserva la altura que usted le dé (56 px) |

  Los diálogos de Multi-View y Track History se abren en la parte del
  widget que ve el visitante, aunque el widget sea más alto que la
  ventana.
- **Desactivar** para un solo iframe con `data-rt-autoheight="off"`.
- **Qué hace el script:** solo lee mensajes de su host RASTATIME, fija
  la altura de los iframes de widget de ese host y comunica a cada
  widget qué parte de él es visible.  No pone cookies y no carga nada
  más.
- **Su sitio web debe permitir el script** igual que el marco (sección
  13): un CMS que elimina `<script>` de los artículos necesita un
  módulo o plantilla que lo conserve (Joomla: un módulo *Custom* cuyo
  editor no filtre scripts), una herramienta de consentimiento de
  cookies debe liberar también el host RASTATIME para scripts, y una
  `Content-Security-Policy` de su sitio necesita el host también en
  `script-src`.

---

## 2. Widget Now Playing — Show

iframe listo para usar:

```html
<iframe src="https://su-emisora.example/embed/now-playing-show"
        width="100%" height="50" frameborder="0"
        scrolling="no" style="border: 0; background: transparent; max-width: 340px;">
</iframe>
<script src="https://su-emisora.example/embed/widgets.js" async=""></script>
```

### Lo que muestra

Dos líneas, cada una con un nombre a la izquierda y una
hora a la derecha:

```
Mañanas                                                   -25:14
Music Hour                                          10:00 - 11:30
```

- **Línea 1**: nombre del programa actual + cuenta atrás hasta el fin (`-MM:SS` o `-H:MM:SS`)
- **Línea 2**: nombre del próximo programa + su ventana `HH:MM - HH:MM`

La cuenta atrás se actualiza cada segundo del lado del
cliente, así que la pantalla se ve fluida. Los datos
subyacentes se refrescan cada 60 segundos (configurable
— vea §7).

### Parámetros URL

| Parámetro | Valores | Por defecto | Efecto |
|---|---|---|---|
| `theme` | `auto`, `dark`, `light` | `auto` | Color del texto. `auto` sigue la página de integración (sección 11), si no el `prefers-color-scheme` del navegador. Fondo siempre transparente. |
| `cache` | entero segundos, 10–3600 | `60` | TTL del caché HTTP del lado del servidor. Más bajo = datos más frescos + más hits backend. |
| `overflow` | `ellipsis`, `marquee` | `ellipsis` | Qué hacer con nombres de programa / pista más anchos que el widget de 340 px. `ellipsis` trunca con `…`; `marquee` desplaza el texto a la izquierda durante 24 s. |
| `timezone` | cualquier zona horaria estándar (`Europe/Madrid`) | predeterminado de la emisora | Todas las horas renderizadas en esta zona. |

> **Nota.** El cuerpo del widget está limitado a **340 px de
> ancho** para encajar en diseños de barra lateral típicos de
> los sitios de emisoras.  Establezca el ancho del iframe en
> 340 en el HTML de integración para un ajuste perfecto.
> (Los widgets Next-Shows / Latest-Shows están limitados a
> 300 px — sirven a un caso de uso de barra lateral más
> estrecho.)

---

## 3. Widget Now Playing — Track

iframe listo para usar:

```html
<iframe src="https://su-emisora.example/embed/now-playing-track"
        width="100%" height="50" frameborder="0"
        scrolling="no" style="border: 0; background: transparent; max-width: 340px;">
</iframe>
<script src="https://su-emisora.example/embed/widgets.js" async=""></script>
```

### Lo que muestra

El mismo diseño de dos líneas que el widget show, pero
para pistas:

```
The Beatles - Hey Jude                                    -02:14
Pink Floyd - Comfortably Numb                       16:00 - 17:30
```

- **Línea 1**: pista actual `Artista - Título` + cuenta atrás hasta el fin
- **Línea 2**: próxima pista `Artista - Título` + su ventana `HH:MM - HH:MM`

Si una pista no tiene metadatos de artista, solo se
muestra el título (y viceversa). Si ninguno está
disponible, la línea muestra "No track playing" / "No
upcoming track" en estilo atenuado.

### Parámetros URL

Igual que el widget show — vea §2.

---

## 4. Widgets Next-Shows / Latest-Shows

Widgets hermanos que listan múltiples episodios **de un solo
programa recurrente** en lugar del envoltorio "qué está sonando
ahora" de los dos widgets Now-Playing.  Útil para una página de
detalle de programa en su sitio: integre el widget en la barra
lateral y los oyentes verán los próximos cuatro episodios (o
los últimos tres, según el widget integrado).

iframe listo para usar (next shows):

```html
<iframe src="https://su-emisora.example/embed/next-shows?show_id=42"
        width="100%" height="140" frameborder="0"
        scrolling="no" style="border: 0; background: transparent; max-width: 300px;">
</iframe>
<script src="https://su-emisora.example/embed/widgets.js" async=""></script>
```

iframe listo para usar (latest shows):

```html
<iframe src="https://su-emisora.example/embed/latest-shows?show_id=42"
        width="100%" height="120" frameborder="0"
        scrolling="no" style="border: 0; background: transparent; max-width: 300px;">
</iframe>
<script src="https://su-emisora.example/embed/widgets.js" async=""></script>
```

### Next y Latest Shows lado a lado

En la página de un programa, los dos widgets caben uno al lado del
otro, como en la vista previa de la página de ajustes.  Si la columna
es demasiado estrecha, Latest Shows pasa debajo de Next Shows:

```html
<div style="display: flex; flex-wrap: wrap; gap: 2em; align-items: flex-start;">
  <div style="flex: 1 1 260px; max-width: 300px;">
    <iframe src="https://su-emisora.example/embed/next-shows?show_id=42"
            width="100%" height="140" frameborder="0" scrolling="no"
            style="border: 0; background: transparent;"></iframe>
  </div>
  <div style="flex: 1 1 260px; max-width: 300px;">
    <iframe src="https://su-emisora.example/embed/latest-shows?show_id=42"
            width="100%" height="120" frameborder="0" scrolling="no"
            style="border: 0; background: transparent;"></iframe>
  </div>
</div>
<script src="https://su-emisora.example/embed/widgets.js" async=""></script>
```

- Cada widget mide como máximo 300 px de ancho y se reduce hasta
  260 px antes de que los dos se coloquen uno debajo del otro: lado a
  lado a partir de un ancho de columna de unos 550 px (2 × 260 px más
  la separación de `2em`), uno debajo del otro por debajo de eso.
  Cambie `260px` para mover ese punto.
- La línea del script solo hace falta una vez por página, también con
  varios widgets.
- La vista previa de la página de ajustes usa `theme=dark`; este código
  sigue a la página (`theme=auto`).  Añada `&theme=dark` a las dos
  direcciones `src` si desea un aspecto fijo.
- Un título por widget va en el `<div>` interior antes del iframe, por
  ejemplo `<h4>Próximos programas</h4>` - o el widget muestra su
  propio título (vea *Título propio y número de episodios* más
  abajo).
- Algunos editores web eliminan los atributos `style` o añaden
  `sandbox=""` a un iframe: inserte el código en la vista de código o
  con un módulo HTML propio y compruebe el código fuente de la página
  después de guardar (vea *Resolución de problemas*).

### Lo que muestra

```
Mañanas
mar 21 may                                  06:00 - 08:00
mié 22 may                                  06:00 - 08:00
jue 23 may                                  06:00 - 08:00
vie 24 may                                  06:00 - 08:00
```

- **Línea de título**: nombre del programa desde `cc_show.name`
- **Título**: el nombre del programa o un texto propio (ver más abajo); puede ocultarse (ajuste **Mostrar un título**, o `?title=0` para una sola incrustación); el
  tamaño de letra lo fija **Tamaño de letra (px)** o `?size=`, el
  color del texto **Color del texto** (selector de color; **Colores del tema** vacía el campo y vuelve a decidir el tema) o
  `?color=` (desde 2026-11-10)
- **Negrita**: ajuste **Texto en negrita** o `?bold=1` (desde
  2026-11-10)
- **Tipo de letra**: ajuste **Tipo de letra** - fuente del sistema
  (predeterminada), Archivo, Arial, Verdana, Georgia, Times
  New Roman, Monospace; o `?font=`.  Archivo (SIL Open Font
  License) se sirve desde `public/fonts/archivo` en este
  servidor, así el widget no consulta ningún CDN de fuentes
  (desde 2026-11-10)
- **Color de fondo**: ajuste **Color de fondo** (selector de
  color; **Transparente** vacía el campo y vuelve a verse la
  página que incrusta) o `?bgcolor=` (desde 2026-11-10)
- **Líneas de lista**: una línea por episodio, la fecha a la
  izquierda, `H:MM - H:MM` a la derecha
- **Formato de fecha** (desde 2026-11-10): se elige en
  Configuración → Widgets → Próximos/últimos programas → **Formato de fecha**, para ambos widgets.  Cuatro variantes en el
  idioma de la emisora (Configuración → General → Idioma
  predeterminado); en español: `mar, 15 dic` (predeterminado),
  `mar, 15 dic`, `mar, 15/12`, `15/12`.  La lista desplegable
  muestra cada variante en el idioma de la emisora.
- La fecha y la hora las escribe el servidor, en la zona
  horaria de la emisora o `?timezone=`.  Por eso las filas
  están completas aunque la página que incrusta bloquee los
  scripts (algunos editores de CMS añaden por sí mismos
  `sandbox=""` a un iframe); solo la actualización automática
  necesita scripts - sin ellos la lista se actualiza al
  volver a cargar la página.

La lista se refresca cada `cache` segundos (vea §7).  Cuando
la línea superior de un widget Next-Shows se desliza al pasado
(el programa ha empezado), se dispara un refresh anticipado en
~1 s para que la línea desaparezca sin esperar el TTL del caché.

### Título propio y número de episodios (desde 2026-12-18)

En Settings → Widgets → Next/Latest Shows cada widget tiene dos
ajustes:

- **Texto del título (Next Shows)** / **Texto del título (Latest
  Shows)**: el texto de la línea de título, con la fuente, el tamaño y
  el color del widget, en lugar del nombre del programa (hasta 60
  caracteres).  `{show}` inserta el nombre del programa, por ejemplo
  `Próximas fechas - {show}`.  Vacío = el nombre del programa, como
  antes.  La línea de título solo aparece con **Mostrar un título**
  activado (o con `?title=1`).
- **Número de episodios (Next Shows)** / **Número de episodios (Latest
  Shows)**: cuántos episodios lista el widget, de 1 a 20; vacío = 4
  (Next) o 3 (Latest).

Ambos se aplican enseguida a todas las incrustaciones, también a las
que ya están en su sitio web.  Por incrustación, `?heading=` y
`?limit=` tienen prioridad, por ejemplo:

```html
<iframe src="https://su-emisora.example/embed/next-shows?show_id=42&title=1&heading=Siguientes%20fechas&limit=6" ...></iframe>
```

En la dirección, escriba un espacio como `%20`; `{show}` funciona tal
cual o como `%7Bshow%7D`.  `heading={show}` muestra solo el nombre del
programa aunque haya un texto de título configurado.  Un widget ya
abierto en un navegador toma los ajustes cambiados en su siguiente
actualización (vea `cache`).

### Fechas de repetición (Next Shows, desde 2026-12-18)

Si otros programas repiten este (Editar Show → Autoloading →
**Repetición del programa**, vea
[Calendario](./CALENDAR.md#repetición-de-otro-programa-desde-2026-10-18)),
Next Shows puede mostrar también sus fechas, ordenadas por inicio y
marcadas con una pequeña etiqueta entre la fecha y la hora:

```
Morning Show
mar 21 may                                  06:00 - 08:00
mar 21 may          Repetición              20:00 - 22:00
mié 22 may                                  06:00 - 08:00
```

- Se activa en Ajustes → Widgets → Next/Latest Shows → **Mostrar
  fechas de repetición (Next Shows)** (desactivado por defecto), o por
  integración con `?repeats=1` (`?repeats=0` lo desactiva para una
  integración).
- **Etiqueta de repetición**: el texto de la etiqueta, como máximo 40
  caracteres.  Vacío = «Repetición» en el idioma de la emisora.
- La repetición de una repetición también cuenta.  El `limit` cuenta
  también las fechas de repetición.
- Latest Shows nunca muestra repeticiones.

### Enlaces para escuchar más tarde (Latest Shows, desde 2026-12-18)

Si su emisora envía sus grabaciones al reproductor RASTAREWIND
(Ajustes → Máquina local → **Exportación para escuchar más tarde**,
vea [Grabación 24/7, sección 6.6](./RECORD_PER_HOUR.md#66-exportación-para-escuchar-más-tarde-a-rastarewind-desde-2026-12-06)),
Latest Shows puede enlazar cada episodio pasado con él:

```
Morning Show
lun 20 may              06:00 - 08:00   ▶ Volver a escuchar
dom 19 may              06:00 - 08:00   ▶ Volver a escuchar
sáb 18 may              06:00 - 08:00
```

- En Ajustes → Widgets → Next/Latest Shows, introduzca en **Página
  para escuchar más tarde (RASTAREWIND)** la dirección de la página
  de su sitio web que contiene el reproductor RASTAREWIND.  Vacío =
  sin enlaces.
- Solo reciben enlace los episodios que RASTAREWIND tiene completos:
  desde el inicio de su ventana (00:00 hora de la emisora, el número
  de días ajustado para la exportación) hasta la última hora
  entregada.  Los episodios más antiguos y el que está en curso no
  reciben enlace.
- El enlace abre la página en la **misma ventana** (toda la página,
  no solo el iframe) con `#e=<episodio>`; el reproductor inicia ese
  episodio.  Un iframe con `sandbox` debe permitir
  `allow-top-navigation-by-user-activation`.
- **Texto del enlace para escuchar más tarde**: como máximo 40
  caracteres.  Vacío = «Volver a escuchar» en el idioma de la
  emisora.
- `?rewind=0` desactiva los enlaces para una integración.
- **Solo episodios disponibles en RASTAREWIND (Latest Shows)**
  (desactivado por defecto, por integración `?rewind=only`): Latest
  Shows muestra solo los episodios pasados que RASTAREWIND tiene, cada
  uno con su enlace; el `limit` cuenta solo esos.  Cuando no queda
  ninguno, el widget muestra **Texto cuando no hay nada para volver a
  escuchar** (vacío = «Por ahora no hay nada para volver a escuchar»
  en el idioma de la emisora).  Con una ventana de 7 días, un programa
  semanal muestra en este modo uno o dos episodios.
- Mientras RASTATIME no sepa qué tiene RASTAREWIND - sin página para
  escuchar más tarde, con la exportación desactivada o con su último
  informe de hace más de dos horas (una avería, o el envío pendiente
  tras ampliar la ventana) -, el widget muestra la lista normal.  Así
  nunca queda vacío por culpa de la exportación.
- Un episodio recién terminado aparece en este modo solo cuando su
  última hora se ha entregado a RASTAREWIND (con partes de 60 minutos,
  hasta aproximadamente una hora después).

### Parámetros URL

| Parámetro | Valores | Por defecto | Efecto |
|---|---|---|---|
| `show_id` | entero (cc_show.id) | — | Identifica el programa. Estable frente a renombres y a cambios de episodios — cada episodio de un programa recurrente comparte este id. **Recomendado sobre `show`.** |
| `show` | cadena (cc_show.name) | — | Fallback cuando `show_id` está ausente.  Coincidencia exacta sensible a mayúsculas/minúsculas — **coincide con todos los programas que comparten el nombre**, así una emisora con un programa "BBC News" por día de semana puede listarlos todos con un solo embed `?show=BBC%20News`.  `show_id` gana cuando ambos están definidos. |
| `limit` | entero 1..20 | ajuste **Número de episodios** (4 next, 3 latest) | Cuántos episodios listar.  Sin el parámetro se aplica el ajuste del widget (desde 2026-12-18). |
| `theme` | `auto`, `dark`, `light` | `auto` | Igual que los widgets de dos líneas — vea §2. |
| `cache` | entero segundos 10..3600 | `60` | Igual que los widgets de dos líneas — vea §7. |
| `overflow` | `ellipsis`, `marquee` | `ellipsis` | Comportamiento del título del programa cuando es más ancho que 300 px. |
| `title` | `0`, `1` | ajuste **Mostrar un título** (activado) | `0` oculta el título (p. ej. en la propia página del programa), `1` lo muestra.  Sin el parámetro se aplica el ajuste de Widgets → Próximos/últimos programas (desde 2026-11-10). |
| `heading` | texto, codificado para la URL, hasta 60 caracteres | ajuste **Texto del título** del widget (vacío = nombre del programa) | Texto de título propio para esta incrustación; `{show}` inserta el nombre del programa, `heading={show}` muestra solo el nombre del programa aunque haya un texto configurado.  El título debe mostrarse (`title`) (desde 2026-12-18). |
| `size` | entero px 10..32 | ajuste **Tamaño de letra (px)** (14) | Tamaño de letra de todo el widget; título y filas crecen con él.  Sin el parámetro se aplica el ajuste (desde 2026-11-10). |
| `bold` | `0`, `1` | ajuste **Texto en negrita** (desactivado) | `1` pone las filas en negrita (el título un grado más grueso), `0` normal.  Sin el parámetro se aplica el ajuste (desde 2026-11-10). |
| `font` | `system`, `archivo`, `arial`, `verdana`, `georgia`, `serif`, `mono` | ajuste **Tipo de letra** (`system`) | Tipo de letra de todo el widget.  `archivo` lo sirve el propio RASTATIME (sin CDN de fuentes), los demás están en prácticamente todos los dispositivos.  Sin el parámetro se aplica el ajuste (desde 2026-11-10). |
| `color` | hex `rrggbb` (con o sin `#`, `#` como `%23`) | ajuste **Color del texto** (vacío = colores del tema) | Color del texto de todo el widget, sustituye los colores del tema; el texto de estado vacío lo usa al 70 %.  Sin el parámetro se aplica el ajuste (desde 2026-11-10). |
| `bgcolor` | hex `rrggbb` (con o sin `#`, `#` como `%23`) | ajuste **Color de fondo** (vacío = transparente) | Fondo de todo el iframe; sin color se ve la página que incrusta.  Sin el parámetro se aplica el ajuste (desde 2026-11-10). |
| `repeats` | `0`, `1` | ajuste **Mostrar fechas de repetición (Next Shows)** (desactivado) | Solo Next Shows: `1` muestra también las fechas de los programas que repiten este, con la etiqueta de repetición; `0` no.  Sin el parámetro se aplica el ajuste (desde 2026-12-18). |
| `rewind` | `0`, `1`, `only` | ajuste **Solo episodios disponibles en RASTAREWIND** (desactivado = `1`) | Solo Latest Shows: `0` desactiva los enlaces en esta integración, `1` enlaza toda la lista, `only` muestra solo los episodios que RASTAREWIND tiene (desde 2026-12-18).  Sin **Página para escuchar más tarde** en Widgets → Next/Latest Shows no hay enlaces, y `only` muestra la lista normal. |
| `timezone` | cualquier zona estándar | predeterminado de la emisora | Todas las horas renderizadas en esta zona. |

> **Consejo.** Elija el programa desde el menú desplegable de
> la página de Configuración (sección siguiente) en lugar de
> teclear el id a mano — la página muestra una vista previa
> en vivo y copia un snippet de iframe listo para usar con
> el id ya rellenado.

### Episodios modificados / cancelados

Los episodios individuales que el operador movió o canceló
(`cc_show_instances.modified_instance = TRUE`) se filtran de
la lista, coincidiendo con la convención que
`Application_Model_Show::getNextShows` usa en el panel
interno.  Un episodio pospuesto no deja por tanto una línea
fantasma en el widget público.

---

## 5. Widget On-Air-Today

Widget compacto de cuadrícula diaria que lista el programa
de hoy — desde el programa actualmente al aire hasta los
siguientes programas, tope a medianoche de la emisora para
que el widget nunca se derrame al programa de mañana.

iframe listo para usar:

```html
<iframe src="https://su-emisora.example/embed/on-air-today"
        width="100%" height="250" frameborder="0"
        scrolling="no" style="border: 0; background: transparent; max-width: 340px;">
</iframe>
<script src="https://su-emisora.example/embed/widgets.js" async=""></script>
```

### Lo que muestra

```
On Air Today                       ← banda de cabecera
────────────────────────────────
16:00 - 16:30    Newslink           ← línea actual (negrita)
16:30 - 17:00    Pages of History (EN)
17:00 - 17:30    L'Info Chez-Vous
17:30 - 04:00    Pages d'histoire
18:30 - 19:00    Choices (EN)
19:00 - 19:30    L'Info chez vous (FR)
```

- **Cabecera**: el título fijado en la página Widgets (por
  defecto «On Air Today»), o "On Air *<fecha>*" cuando un día
  específico está fijado vía `?day`
- **Líneas**: `HH:MM - HH:MM` a la izquierda, nombre del
  programa a la derecha.  La línea actualmente al aire se
  renderiza en **negrita** para que el operador (y el
  oyente) vea de un vistazo qué línea está en vivo.
- **Enlaces**: un programa con una **Programa → Editar →
  URL** configurada renderiza su nombre como enlace
  cliqueable que abre en una nueva pestaña (`target="_blank"
  rel="noopener noreferrer"`).  Los programas sin URL
  renderizan como texto plano.

La lista se refresca cada `cache` segundos (vea §7).  Cuando
la hora de fin de la línea actual pasa, se dispara un
refresh anticipado en ~1 s para que el resaltado en negrita
migre a la línea siguiente sin esperar el TTL del caché.

### Parámetros URL

| Parámetro | Valores | Por defecto | Efecto |
|---|---|---|---|
| `limit` | entero 1..20 | `6` | Total de líneas (current + próximas).  Por defecto = 1 current + 5 próximas. |
| `day` | `YYYY-MM-DD` | hoy | Fija un día específico (en la zona horaria resuelta) para renderizar vistas históricas o futuras.  Cuando se omite o iguala a hoy, el widget filtra los programas ya emitidos; para cualquier otro día lista todos los programas cuyo inicio cae en la ventana de 24 h. |
| `theme` | `auto`, `dark`, `light` | `auto` | Igual que los otros widgets — vea §2. |
| `cache` | entero segundos 10..3600 | `60` | Igual que los otros widgets — vea §7. |
| `overflow` | `ellipsis`, `marquee` | `ellipsis` | Comportamiento de nombres de programa más anchos que 340 px. |
| `link` | `underline`, `plain` | `plain` | Renderizado de enlaces para nombres de programa: `plain` (por defecto) quita el subrayado para que los nombres se fundan con el texto en negrita de las filas; `underline` reactiva la affordance estándar de hipervínculo.  Con `plain` la affordance sólo sobrevive vía el cursor puntero al hover. |
| `timezone` | cualquier zona IANA | predeterminado de la emisora | Define "hoy" y renderiza todas las horas en esta zona. |

> **Límite del día.** "Hoy" es el día calendario de la
> emisora — 00:00 a 24:00 en la zona horaria de la emisora
> (o en `?timezone` cuando se sobrescribe).  Un programa
> que comenzó ayer 23:30 y aún está al aire a las 14:00 hoy
> cuenta como la línea actual.  Un programa que comienza
> mañana 00:30 **no** se lista aunque el `limit` lo
> permitiría — el tope es duro.

### Episodios modificados / cancelados

Misma convención que los widgets Next-Shows / Latest-Shows
— las filas con `cc_show_instances.modified_instance = TRUE`
se filtran para que un episodio pospuesto / cancelado no
deje una línea fantasma en el widget público.

### Página de configuración

**Configuración → Widgets → On Air Today** aloja:

- **Title** (desde el 25/10/2026): el texto de la cabecera;
  vacío = «On Air Today» en el idioma de la emisora.
- La etiqueta de estado vacío (por defecto `No shows on air
  today`, fallback al inglés por defecto cuando está vacío).
- Una vista previa iframe en vivo sobre fondo oscuro.
- El código `<iframe>` de integración listo-para-usar con
  la URL absoluta de la emisora pre-rellenada.

Sin selector de programa — el widget extrae automáticamente
del programa en vivo para toda la jornada de la emisora.

---

## 6. Widget Weekly Schedule

Un widget de pestañas de 7 días — el reemplazo modernizado
del embed jQuery + Handlebars heredado.  Cabecera compacta
con navegación ◀ / ▶, pestañas día-de-semana, y lista de
filas por día.

iframe listo para usar:

```html
<iframe src="https://su-emisora.example/embed/weekly-program"
        width="100%" height="670" frameborder="0"
        scrolling="no" style="border: 0; background: transparent; max-width: 670px;">
</iframe>
<script src="https://su-emisora.example/embed/widgets.js" async=""></script>
```

### Lo que muestra

```
◀  21 May – 27 May 2026                ▶            ← banda de cabecera
MON  TUE  WED  THU  FRI  SAT  SUN                   ← pestañas
 21   22   23   24   25   26   27                      (hoy circulado)
─────────────────────────────────────────────────
06:00 - 08:00    Mañanas                            ← lista de filas
08:00 - 10:00    Newslink                              (por pestaña activa)
...
```

- **Banda de cabecera**: ◀ botón → semana anterior, etiqueta
  de rango semanal centrada (p.ej. "21 May – 27 May 2026"),
  ▶ botón → semana siguiente.  Hacer clic actualiza el
  parámetro `week_offset` de la URL iframe en su sitio vía
  `history.pushState` y recarga.
- **Pestañas día**: 7 pestañas (Lun … Dom en el idioma de la
  emisora).  La pestaña de hoy está decorada con un anillo
  pill sutil alrededor del número del día.
- **Lista de filas**: por pestaña, una fila por programa.
  Hora a la izquierda, nombre a la derecha.  Los nombres
  enlazados a una `cc_show.url` renderizan como enlaces
  que abren en una nueva pestaña.

### Parámetros URL

| Parámetro | Valores | Por defecto | Efecto |
|---|---|---|---|
| `week_offset` | entero -2..4 | `0` | Fija la ventana a ±N semanas de la semana actual, que empieza el día fijado en Ajustes → General → La semana comienza el (desde el 25/10/2026; antes, la ventana empezaba hoy).  Cap ajustado (-2 / +4) porque los casos de uso homepage pública rara vez necesitan un rango más amplio; los botones ◀ / ▶ se desactivan en el límite. |
| `theme` | `auto`, `dark`, `light` | `auto` | Igual que los otros widgets — vea §2. |
| `cache` | entero segundos 10..3600 | `60` | Igual que los otros widgets — vea §8. |
| `overflow` | `ellipsis`, `marquee` | `ellipsis` | Comportamiento de nombres de programa más anchos que 400 px. |
| `link` | `underline`, `plain` | `plain` | Renderizado de enlaces de nombres de programa (vea On-Air-Today §5). |
| `bg` | URL de una imagen | ninguna | Imagen de fondo opcional (cover-posicionada) en lugar del relleno transparente por defecto. |
| `bgcolor` | color hex, p.ej. `#222222` | ninguna | Color de fondo opcional como cadena hex (3, 6 u 8 caracteres con alpha — p.ej. `#fff`, `#112233`, `#11223388`).  Renderiza detrás de `?bg` cuando ambos están definidos.  Valores no-hex se rechazan por razones de seguridad. |
| `timezone` | cualquier zona IANA | predeterminado de la emisora | Todas las horas renderizadas en esta zona. |

> **Pestaña de hoy + estado activo.**  La pestaña día-de-
> semana correspondiente a la fecha de hoy se rellena con
> el color de acento (por defecto LibreTime teal
> `#459B8F`) para que el operador vea de un vistazo dónde
> está en la semana.  La pestaña del panel actualmente
> activo recibe un subrayado de color de acento.  El
> hover sobre una pestaña o los botones ◀ / ▶ enciende
> el mismo color de acento con alpha baja — pista de
> interactividad sutil.

> **Auto-scroll al programa actualmente al aire.**  Cuando
> la pestaña activa es hoy, el widget desplaza el programa
> que se está emitiendo ahora al centro del viewport del
> panel — para que el visitante aterrice directamente en
> "lo que suena ahora" en lugar de tener que desplazarse
> por la programación de la madrugada.  El programa en
> curso también se marca con un borde izquierdo color
> acento para que el visitante lo identifique tras el
> desplazamiento.  Sin efecto cuando hoy tiene un hueco
> de programación o cuando otro día está activo.

> **Ancho.** El widget Weekly Schedule mide **670 px de ancho**
> (ampliado desde 400 px el 2026-05-25 a petición del operador —
> todas las fuentes, paddings y la max-height del panel-día se
> escalaron proporcionalmente).  El snippet de embebido
> recomendado usa `width="100%"` con `max-width: 670px` y
> `height="670"` como alternativa; con la línea script la altura
> sigue al día elegido (vea *Altura automática*).  Hasta el
> 2026-11-12 el snippet de este capítulo aún decía 400 × 560.
>
> **Smartphones.** Por debajo de 670 px el widget sigue el ancho del
> iframe; cabe en una pantalla de smartphone de 350 px (iframe
> `width="100%"`).  Desde el 25/10/2026 la hora y el nombre del
> programa usan una letra más pequeña (unos 14 px en vez de 19 px),
> así que la mayoría de los nombres caben en una línea; un nombre muy
> largo termina en «…».

### Episodios modificados / cancelados

Misma convención que los otros widgets —
`modified_instance = TRUE` se filtran.

### Página de configuración

**Configuración → Widgets → Weekly Schedule** aloja la
personalización de la etiqueta de estado vacío ("No shows
scheduled on this day" por defecto), un iframe de vista
previa en vivo sobre fondo oscuro, y el código `<iframe>`
de integración listo-para-usar.

---

## 7. Widget Multi-View Schedule

Widget calendario basado en **FullCalendar 6.1.10** (integrado
localmente, sin dependencia de CDN).  Tres vistas conmutables:
**Day**, **2-Day**, **Week**.  Layout time-grid con slots de
programa coloreados, línea now-indicator, auto-scroll al
programa actualmente al aire, y modal de apertura al clic con
descripción + enlace URL.

iframe listo para usar:

```html
<iframe src="https://su-emisora.example/embed/multi-view-schedule"
        width="100%" height="600" frameborder="0"
        scrolling="no" style="border: 0; background: transparent;">
</iframe>
<script src="https://su-emisora.example/embed/widgets.js" async=""></script>
```

### Lo que muestra

- **Banda de cabecera**: botón **Today** a la izquierda del
  todo (vuelve a ahora y re-dispara el auto-scroll), ◀ / ▶
  navegación, etiqueta de rango de fechas centrada,
  conmutador de vista (DAY / 2-DAY / WEEK).  La vista WEEK
  empieza el día fijado en Ajustes → General → La semana
  comienza el.
- **Time-grid**: 24h, slots 15 min, etiquetas horarias
  60 min.  Línea now-indicator en color de acento.
- **Slots de programa**: desde `cc_show_instances` JOIN
  `cc_show`.  Color de fondo desde el `background_color`
  configurado (Calendario → Programa → Editar → Estilo).
  El programa actualmente al aire recibe un anillo de
  acento.
- **Clic**: abre un modal con nombre, rango horario,
  descripción y enlace click-through a la URL del
  programa (si está configurada).

### Parámetros URL

| Parámetro | Valores | Por defecto | Efecto |
|---|---|---|---|
| `view` | `day`, `2day`, `week` | `day` | Vista inicial.  El visitante puede cambiar vía botones in-widget. |
| `theme` | `auto`, `dark`, `light` | `auto` | Igual que los otros widgets — vea §2. |
| `clock` | `24`, `12`, `auto` | `24` | Formato hora-del-día en eje horario, slots de programa y modal.  `24` fuerza estilo `17:00` independiente de la locale; `12` fuerza `5 PM`; `auto` deja que FullCalendar elija según locale. |
| `cache` | entero segundos 10..3600 | `300` (5 min) | TTL caché HTTP del servidor para el feed JSON.  Por defecto más alto que los otros widgets. |
| `bg` | URL de una imagen | ninguna | Igual que el widget Weekly Schedule — vea §6. |
| `bgcolor` | color hex | ninguna | Igual que el widget Weekly Schedule — vea §6. |
| `timezone` | cualquier zona IANA | predeterminado de la emisora | Todas las horas renderizadas en esta zona. |

### Página de configuración

**Configuración → Widgets → Multi-View Schedule** aloja la
etiqueta de estado vacío, un iframe de vista previa en vivo
sobre fondo oscuro, y snippets de código de integración
listos-para-usar para las tres vistas por defecto.

### Rendimiento

- **FullCalendar alojado localmente** bajo
  `/js/libs/fullcalendar/` (~282 KB JS + ~26 KB locales).
  Sin round-trip CDN, sin dependencia de red externa.
- **CSS empaquetado en el JS** por FullCalendar 6 — sin
  carga de hoja de estilos separada.
- **Lazy event-fetch**: FullCalendar obtiene solo los
  eventos del rango actualmente visible.

---

## 8. Widget Track History

Registro de reproducción de pistas — el visitante elige un
día de los últimos 7, selecciona un tamaño de página (10 /
20 / 50 / 100), y el widget muestra las pistas reproducidas
en orden cronológico inverso.  Clic en una fila → modal con
metadatos + contexto de programa + enlace URL.

iframe listo para usar (~500 px de alto):

```html
<iframe src="https://su-emisora.example/embed/track-history"
        width="100%" height="500" frameborder="0"
        scrolling="no" style="border: 0; background: transparent;">
</iframe>
<script src="https://su-emisora.example/embed/widgets.js" async=""></script>
```

### Parámetros URL

| Parámetro | Valores | Por defecto | Efecto |
|---|---|---|---|
| `date` | `YYYY-MM-DD` | hoy | Día a cargar.  Limitado a `[hoy - 6 días, hoy]`. |
| `time` | `HH:MM` (24h) | ahora (hoy) / 23:59 (día pasado) | Cota superior de hora.  Pistas finalizadas ANTES de este punto, más recientes primero. |
| `pagesize` | `10`, `20`, `50`, `100` | `10` | Pistas por página. |
| `exclude_short` | `0`, `1` | Preferencia (por defecto `1`) | Ocultar pistas más cortas que `min_sec` segundos (jingles / station IDs). |
| `min_sec` | entero 1..3600 | Preferencia (por defecto `60`) | Umbral en segundos para el filtro exclude-short. |
| `theme` | `auto`, `dark`, `light` | `auto` | Igual que los otros widgets. |
| `cache` | entero segundos 10..3600 | `60` | TTL caché HTTP. |
| `bg`, `bgcolor` | URL / hex | ninguna | Igual que los otros widgets. |
| `timezone` | cualquier zona IANA | predeterminado de la emisora | Todas las horas en esta zona. |

**Formato de fila**: `HH:MM - HH:MM Artista - Título` — hora inicio + fin a la izquierda, luego artista / título en **negrita**.

La página **Configuración → Widgets → Historial de pistas** aloja además la casilla **Excluir pistas cortas** + el campo de umbral en segundos (estilo Auto-Expiry — el campo segundos aparece solo cuando la casilla está marcada).

Fuente: `cc_playout_history` LEFT JOIN `cc_files` LEFT JOIN
`cc_show_instances` → `cc_show` con fallback en
`cc_playout_history_metadata`.  Seis tipos de filas:

1. **Reproducciones de archivo programadas** (`file_id IS
   NOT NULL`) — título / artista desde `cc_files`.
2. **Items webstream programados** (`file_id IS NULL`) —
   escritas por `insertPlayedItem()` para items con
   `stream_id`.  Bloque sintético con
   `title = cc_webstream.description` (fallback a
   `name` si description está vacío) y
   `artist = cc_webstream.name`.
3. **Items line-in programados** (`file_id IS NULL`,
   **solo RASTATIME**, requiere migración 0047
   `cc_schedule.linein_id`) — escritas por
   `insertPlayedItem()` para items con `linein_id`
   (el operador arrastró una line-in de la Library a un
   programa, p.ej. "Jabra-Mikro").  Bloque sintético con
   `title = rastatime_linein.description` (texto
   libre, fallback al nombre corto si description
   vacío) y `artist = rastatime_linein.name` (etiqueta
   corta).  `linein_id` se lee vía SQL bruto porque las
   clases ORM Propel se generaron antes de la migración
   RastaTime.
4. **Pistas webstream** (`file_id IS NULL`) — escritas
   por `insertWebstreamMetadata()` por cada metadata
   ICY entrante.
5. **Sesiones Live-Show** (`file_id IS NULL`) — nuevo
   2026-05-23.  Escritas por `ensureLiveShowLogged()`
   como side-effect en `/api/live-info(-v2)`.  Detecta
   episodios con `time_filled = '00:00:00'`.
   Artist = "Live Show".
6. **Cambios manuales de fuente Dashboard** (`file_id IS
   NULL`) — escritas por `insertLineInLog()` al
   alternar Master/Show Source.  Artist = "Master
   Source" / "Show Source".

Etiqueta para tipos 5+6 configurable bajo Configuración
→ Widgets → Historial de pistas → "Line-Input label".  El tipo
3 usa en su lugar el `name` por-line-in de
`rastatime_linein`, que el operador configura en la
Line-In Library.

En el modal: encima de la línea del nombre de programa
está ahora la etiqueta **"Played in the show:"**.  Para
entradas webstream sin enlace de episodio el bloque
de contexto se oculta.

**Configuración → Widgets → Historial de pistas** aloja la
etiqueta de estado vacío, el texto del botón Load more
(**Load more button text**, vacío = valor traducido del
idioma de la emisora, p. ej. «Cargar más»; desde
2026-11-10), vista previa en vivo, y dos snippets
listos-para-usar (pagesize 10 + 50).

El widget ocupa exactamente la altura del iframe.  Si las
filas no caben (pagesize mayor, Load more), la lista se
desplaza con su propia barra; la cabecera y el botón Load
more siguen visibles (desde 2026-11-10).  Con la línea script
(vea *Altura automática*) el iframe crece en cambio con las filas
y la página se desplaza.

---

## Widget Stream Player (`/embed/player`)

> Reconstruido el 18/09/2026 en el estilo de las olas — el
> reproductor jQuery de 2015 desapareció.  Las URL de inserción
> antiguas siguen funcionando sin cambios.

Botón de escucha en directo para la página pública.  Reproduce los
streams habilitados en **Settings → Streams**: el widget prefiere
streams móviles en pantallas pequeñas, conserva solo los formatos
decodificables por el navegador del visitante y cae automáticamente
al siguiente stream si uno falla.  Las líneas now-playing, programa
y **Next** se refrescan por el endpoint de datos de los widgets; un
host Icecast configurado como localhost se reescribe al host de la
página para oyentes remotos.

Dos layouts:

* **card** (por defecto) — panel compacto, con control de volumen
  (recordado por navegador).
* **bar** — barra de 56 px a ancho completo, pensada fija al pie de
  la página (la portada de la emisora la usa).

Parámetros de URL (todos opcionales):

| Parámetro | Valores | Significado |
|---|---|---|
| `title` | texto | Texto de cabecera; sin él, la cabecera se oculta. |
| `theme` | `auto` / `dark` / `light` | El mismo theming de todos los widgets. |
| `layout` | `card` / `bar` | Layout; el antiguo `style=premium` sigue mapeando a `bar`. |
| `stream` | `auto` / nombre | Fijar un stream configurado en lugar de la elección automática. |
| `cache` | `10`..`3600` | Caché del poll de metadatos en segundos. |

Los códigos de inserción con vista previa están en **Settings →
Widgets → Player**.  Los textos de estado vacío se comparten con
los widgets Now-Playing (sección 9).

---

## Widget Song Request (`/embed/song-request`)

El lado del oyente de las [Song Requests](./SONG_REQUESTS.md): los
oyentes buscan entre las canciones del pool de peticiones y piden una
con un clic.  El pool, los programas de peticiones y las salvaguardas
se describen en ese capítulo, §6.

**Settings → Widgets → Song Request** (desde el 2026-11-13) ofrece:
- un bloque **Status**: el pool (con un enlace a Settings → General),
  cuántas canciones se pueden pedir, las peticiones abiertas y la
  última, los programas de peticiones (programas cuya playlist de
  autoloading contiene un smart block con *Use requests*) y si se
  muestran las carátulas (Public RASTATIME API);
- **Textos para los oyentes** (desde el 2026-11-14): un campo por cada texto
  del widget - campo de búsqueda, carga, pool vacío, sin resultados,
  las dos notas, el botón, las cuatro respuestas y «no disponible».
  Un campo vacío conserva el texto estándar, que aparece en gris en el
  campo;
- una vista previa en directo sobre fondo oscuro - un clic en el botón
  de petición crea una petición real;
- el código de inserción listo para usar con la línea de script.

El único parámetro de URL es `theme` (`auto` / `dark` / `light`).

**Textos propios.**  Los textos estándar siguen el idioma de la emisora
(Settings → General → Default Language; traducidos desde el
2026-11-13), y el texto en gris de cada campo los muestra en ese
idioma.  Un texto propio aparece exactamente como lo escribe,
independientemente del idioma de la emisora: escríbalo en el idioma de
su web.  Tres textos admiten números: en el campo de búsqueda,
`{total}` se convierte en el número de canciones que se pueden pedir
(*Buscar en {total} canciones…*); en la nota bajo la lista, `{shown}`
en el número de canciones listadas y `{total}` en el tamaño del pool;
en la nota sobre muchos resultados, `{shown}` en el número de
resultados listados.  El botón admite hasta 40 caracteres y cualquier
otro texto hasta 200.  Para volver al texto estándar, vacíe el campo y
guarde.  Tras guardar, la vista previa de la página muestra los textos
nuevos.

---

## 9. Personalizar las etiquetas de estado vacío

Cuando no hay programa o pista actual / próxima, el widget
muestra un breve texto placeholder.  Los operadores pueden
personalizar los cuatro placeholders sin tocar el código bajo:

**Configuración → Widgets → Programa/pista actual**

| Etiqueta de configuración | Valor por defecto |
|---|---|
| No show on air: | `No show on air` |
| No upcoming show: | `No upcoming show` |
| No track playing: | `No track playing` |
| No upcoming track: | `No upcoming track` |

Las ediciones se persisten en `cc_pref` y son recogidas por
el widget dentro de un TTL de caché (por defecto 60 segundos).
Deje un campo vacío para volver al inglés por defecto mostrado
en su placeholder.

La misma página de configuración aloja también:

- una **vista previa en vivo** de ambos widgets lado a lado;
- el **código de integración `<iframe>` listo-para-usar** para
  cada widget con la URL absoluta de la emisora pre-rellenada.

Los widgets Next-Shows / Latest-Shows tienen su propia página
de etiquetas en:

**Configuración → Widgets → Próximos/últimos programas**

| Etiqueta de configuración | Valor por defecto |
|---|---|
| No upcoming shows: | `No upcoming shows` |
| No past shows: | `No past shows` |

Esta página también aloja un **menú desplegable de selección
de programa** que controla los iframes de vista previa y los
snippets de código de integración — elija el programa,
pulse Guardar, y copie el bloque `<iframe ...>` generado con
`show_id` ya integrado en la URL.

---

## 10. El parámetro `cache` — ¿qué TTL?

El servidor almacena en caché los datos subyacentes
durante `cache` segundos antes de regenerarlos. El polling
JS dentro del iframe coincide con esta cadencia, por lo
que bajo alta carga cada visitante alcanza el **caché del
navegador** en lugar de su backend.

Valores recomendados:

| `cache=` | Cuándo |
|---|---|
| `30` | Pantalla de alta precisión, ej. pantalla del lobby. ~2 hits backend/min por navegador. |
| `60` (por defecto) | Página de inicio pública con tráfico moderado. Buen equilibrio entre frescura y carga. |
| `120`–`300` | Integración de muy alto tráfico. Cambie hasta 5 min de obsolescencia por un orden de magnitud menos hits backend. |
| `> 600` | No recomendado — el programa / pista mostrada a menudo ya ha terminado cuando el navegador vuelve a consultar. |

> **Consejo del operador.** El widget compensa los datos
> obsoletos: cuando pasa la hora de fin del item actual
> (calculada del lado del cliente desde los timestamps
> absolutos en el payload), el JS dispara una consulta
> inmediata sin esperar el próximo intervalo. Así una
> integración `cache=300` cambia a la próxima pista en
> ~1 s — la obsolescencia solo afecta a la primera
> visualización después de una pausa inactiva larga.

> **Cómo funciona bajo el capó.** Ambos endpoints de
> widget establecen `Cache-Control: public,
> max-age=<cache>`. Apache sirve el HTML del iframe; el
> JS dentro del iframe consulta `/embed/now-playing-data`
> (mismo TTL de caché). El endpoint JSON extrae de
> `Application_Model_Schedule::GetPlayOrderRange()` — la
> misma fuente que `/api/live-info` — pero recortado a
> ~1-2 kB de payload.

---

## Carátulas (`?art=`)

> Añadido el 18/09/2026.

Dos widgets pueden mostrar la carátula del tema en curso:

| Widget | Por defecto | Cómo cambiarlo |
|---|---|---|
| Stream Player | casilla **Mostrar carátula** en Settings → Widgets → Player (activada de fábrica) | por inserción: `?art=on` / `?art=off` |
| Now Playing — Track | **desactivado** | por inserción: `?art=on` |

La casilla del reproductor es un ajuste guardado: también rige las
inserciones sin parámetro `art` — incluida la barra de la portada de
la emisora.  Un `?art=` explícito en la URL de inserción siempre
tiene prioridad.

Now Playing queda *desactivado* por defecto a propósito: ese widget
está documentado con `height="50"`, así que las carátulas son
opt-in.  Con `?art=on` la caja crece a unos 48 px — dé al iframe
`height="56"` o más, o añada la línea script (vea *Altura
automática*): entonces la altura sigue sola.

El Track History no muestra carátulas.

Qué esperar:

* **Primero la carátula del tema, después la imagen del programa.**
  Un tema con carátula muestra la suya.  En todo lo demás — webstream,
  Line-In, tema sin carátula — el widget muestra desde 2026-09-30 la
  **imagen del programa en curso** (Calendar → programa → *Show
  image*): un relé en directo como la hora de la BBC lleva así la
  imagen que dio a ese programa.  Sin imagen de programa se muestra
  la **carátula predeterminada** (Settings → Widgets → Player, desde
  2026-10-01; reducida a 256 px al subirla), y sin ella la imagen
  simplemente se omite y el texto ocupa su lugar.  La imagen del
  programa se sirve tal como se subió (sin miniatura) — manténgala
  ligera, unos cientos de KB como máximo.
* **El Stream Player sigue el Stream Label.**  Con *Artist - Title* o
  *Show - Artist - Title* (Settings → Streams) el reproductor funciona
  como arriba.  Con *Station name - Show name* el oyente no conoce el
  tema; por eso el reproductor (desde 2026-10-01) nombra el programa
  en el titular con el nombre de la emisora debajo, muestra la imagen
  del programa o la carátula predeterminada — nunca una carátula de
  tema — y su línea *Next* nombra el siguiente programa.  El widget
  Now Playing — Track mantiene el orden «tema primero»: es por
  definición un widget de tema.
* **Las carátulas necesitan la API pública.**  Vienen del mismo
  endpoint que usa el widget Song Request, sujeto a Settings →
  Preferences → *Public API*.  Con el interruptor apagado los widgets
  siguen funcionando, solo que sin imágenes.

Si las carátulas aparecen pocas veces, la causa casi siempre es la
biblioteca y no el widget: solo los archivos cuya carátula se importó
tienen una.

---

## 11. Temas

Tres modos, controlados vía el parámetro `theme`:

| `theme=` | Efecto |
|---|---|
| `auto` (por defecto) | Sigue la página de integración: con la línea `widgets.js` en la página (sección *Altura automática*), el widget lee el color de la página detrás de él - texto claro sobre página oscura, texto oscuro sobre clara - y sigue al instante un cambio claro/oscuro de la página. Sin el script, o si detrás del widget solo hay una imagen, decide el ajuste del navegador del visitante (`prefers-color-scheme`). |
| `dark` | Fuerza texto claro. |
| `light` | Fuerza texto oscuro. |

Desde el 2026-12-18, `auto` sigue a la página y no al navegador
del visitante: antes, un sitio oscuro mostraba texto oscuro a
todo visitante con el navegador en claro.  Una página cuyo color
el script no puede leer (una imagen de fondo) lo indica ella
misma con `data-rt-scheme="dark"` o `"light"` en el iframe;
cambiar el atributo cambia también el widget.

El fondo del widget es **siempre transparente**.

---

## 12. Autenticación

Ninguna. Los widgets Now-Playing son intencionalmente
públicos.

No exponen: contadores de oyentes, estado de fuente del
stream, nombres de operadores, estado de grabación, IDs
internos.

---

## 13. Integración cross-origin

Dos ajustes deciden si un navegador muestra un widget
dentro de otro sitio web.  Ambos deben permitirlo; de lo
contrario el navegador muestra un marcador de posición en
lugar del widget (Firefox: «no puede abrir esta página
incrustada»).

1. **Lado de RASTATIME (host HTTPS público).** La interfaz
   del estudio se envía con `X-Frame-Options: SAMEORIGIN`
   para que ningún otro sitio pueda incrustarla.  Para los
   widgets bajo `/embed/` esta cabecera se sustituye por
   `Content-Security-Policy: frame-ancestors 'self' <sitios>`
   en cuanto los sitios permitidos figuran en
   `config\apache-site.conf` (desde 2026-11-10):
   ```
   Define RT_EMBED_ANCESTORS "https://radio.example.org https://www.radio.example.org"
   ```
   Separados por espacios, cada uno con `https://`; después
   reinicie Apache (`RASTATIME-APACHE`; los streams de
   escucha bajo `/stream/` se reconectan, así que elija un
   momento tranquilo).  Sin esa línea solo el propio host
   de RASTATIME puede mostrar los widgets.  La dirección LAN
   por http no envía ninguna de las dos cabeceras.
2. **Lado de su sitio web.** Si su sitio envía su propia
   cabecera `Content-Security-Policy`, debe permitir marcos
   del host de RASTATIME, p. ej.
   `frame-src 'self' https://rastatime.example.org;`.
   Una política con solo `default-src 'self'` bloquea todos
   los widgets incrustados.  Esto se configura en el
   servidor web o en el CMS de su sitio, no en RASTATIME.

Comprobación: abra el sitio y luego la consola del
navegador (F12).  «Refused to display … X-Frame-Options» o
«frame-ancestors» apunta al lado 1, «violates … frame-src /
default-src» al lado 2.

---

## 14. Resolución de problemas

### "El widget muestra 'No show on air' pero un programa está corriendo"

- Verifique vía el [Panel](./DASHBOARD.md).
- El caché del servidor puede tener datos obsoletos.
  Espere hasta `cache` segundos.

### "El widget no muestra nada (iframe vacío)"

- Verifique que la URL sea accesible desde el contexto
  del navegador de la página integradora.
- Verifique la consola del navegador.

### "El widget conserva su altura fija / se corta"

- ¿Está la línea `<script src=".../embed/widgets.js">` en la
  página publicada?  Algunos editores eliminan `<script>` al
  guardar - revise el código fuente de la página.
- Consola del navegador (F12): un script bloqueado («Refused to
  load the script», una herramienta de consentimiento)
  corresponde al lado 2 de la sección 13 - libere el host
  RASTATIME para scripts.
- El iframe no debe llevar `data-rt-autoheight="off"`, y su
  `src` debe apuntar al mismo host RASTATIME que el script.

### "Texto oscuro sobre página oscura (o claro sobre clara)"

El widget funciona con `theme=auto` y no ve la página: añada la
línea `<script src=".../embed/widgets.js" async=""></script>`
(sección *Altura automática*) o use `?theme=dark` /
`?theme=light`.  Si detrás del widget solo hay una imagen,
ponga `data-rt-scheme="dark"` (o `"light"`) en el iframe.

### "El fondo del widget es blanco pero quiero oscuro"

Añada `?theme=dark` a la URL.

### "La cuenta atrás muestra -00:00 y se queda ahí"

La hora de fin del item actual ha pasado pero el widget
no ha recogido aún los nuevos datos. Auto-recupera en
~1 s. Si persiste, el motor de playout puede estar
detenido — verifique `Get-Service RASTATIME-PLAYOUT`.

### "El widget On-Air-Today está vacío aunque hay programas programados"

- Verifique que *hoy* en la zona horaria de la emisora aún
  tiene programas próximos: ya de noche el widget queda
  legítimamente vacío hasta que la próxima medianoche de
  la emisora pase.  Para mirar hacia adelante, fije un
  día específico vía `?day=YYYY-MM-DD`.
- Confirme que los programas realmente estén programados
  en el Calendario — los episodios cancelados
  (`modified_instance = TRUE`) se filtran by-design.
- Si la URL del iframe contiene `?timezone=...`, eso
  sobrescribe la zona horaria de la emisora para el cálculo
  de "hoy".  Un embed `?timezone=Asia/Tokyo` mostrará el
  hoy de Tokio, que puede ya ser mañana en la emisora.

### "El widget Next / Latest Shows muestra el placeholder vacío"

- Verifique que la URL del iframe contenga `?show_id=N`
  (preferido) o `?show=Nombre`.  La página de Configuración
  (§5) genera el snippet con el id ya integrado — cópielo
  desde ahí en lugar de armar la URL a mano.
- Confirme que el programa realmente tenga episodios
  futuros en el Calendario (para Next Shows) o haya salido
  al aire al menos una vez (para Latest Shows).  Un
  programa nuevecito sin episodios emitidos muestra el
  placeholder vacío en el widget Latest hasta que termine
  el primer episodio.
- Las filas `modified_instance = TRUE` se filtran by-design
  (coincide con el panel interno).  Un programa cuya
  único episodio próximo fue movido o cancelado muestra
  vacío hasta que se genere un nuevo episodio.

### "El enlace para escuchar más tarde no hace nada al hacer clic"

La dirección aparece cuando el ratón está sobre el enlace, pero un
clic no abre la página: el iframe de su sitio web lleva un atributo
`sandbox` (algunos editores web añaden `sandbox=""` por su cuenta).
Un marco con sandbox no puede cambiar la página que lo rodea, y el
navegador descarta el clic sin aviso.  Quite el atributo en la vista
de código del editor, o permita lo que el widget necesita:

```html
sandbox="allow-scripts allow-same-origin allow-top-navigation-by-user-activation"
```

Sin `allow-scripts` el widget tampoco se actualiza, no ajusta su altura
y no sigue los colores de la página.  Compruebe el código fuente de la
página después de guardar - si el editor vuelve a poner `sandbox=""`,
inserte el iframe sin pasar por el editor (por ejemplo con un módulo
HTML propio).

### "El editor web muestra un error en la línea del script"

El código de inserción copiado antes del 18 de diciembre de 2026
termina en `async></script>`, un atributo sin valor.  Es HTML válido,
pero algunos editores web (por ejemplo Joomla) lo rechazan al guardar
el artículo.  Escriba `async=""` en su lugar - desde esa fecha las
páginas de ajustes entregan el código así:

```html
<script src="https://su-emisora.example/embed/widgets.js" async=""></script>
```

---

## A dónde ir después

* [Panel](./DASHBOARD.md) — la versión interna de los
  mismos datos.
* [Streams](./STREAMS.md) — los streams de audio
  subyacentes.
* [BACKLOG.md](../../../BACKLOG.md) — próximas olas de
  widgets.
