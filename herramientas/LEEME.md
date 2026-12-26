# Agregar piezas al Taller de mapas

Las piezas nuevas van sueltas en `taller/extra/` y se anotan en `taller/extra/lista.json`. El Taller las lee al abrir; no hay que tocar las láminas de `taller/p/` ni `piezas.json`.

## Reglas de las piezas (las fijó el dueño)

1. Que se miren realistas.
2. Vistas desde arriba.
3. Que desde arriba se entienda qué son.
4. Los edificios van vacíos por dentro y los objetos de adentro se hacen por separado.

## Pasos

1. Dibujar la pieza en 3D con Blender desde Python (`pip install bpy numpy scipy pillow`). `3d/lib.py` trae la luz, los materiales y `render()`; los demás archivos son los que hicieron las piezas actuales y sirven de modelo. Se ejecutan dentro de `herramientas/3d` y guardan el PNG en `3d/out/`. La luz viene de arriba a la izquierda; no cambiarla, para que combine.
2. Mirar el PNG sobre pasto y sobre madera antes de subirlo.
3. Agregarla:

       python3 agrega.py 3d/out/cerezo.png arbol_cerezo --nombre "Cerezo" --cat bosque --lado 3.4 --paso tronco --altura 4

4. Abrir el Taller en local (`python3 -m http.server` en la raíz), ponerla en un mapa y ponerlo en la mesa.
5. Subir a `main`.

## Muchas piezas de una vez

`3d/mina.py` es el mejor modelo: cada pieza es una función corta, medida en casillas, y `python3 mina.py C 40 270` dibuja la hoja C entera (40 muestras, 270 píxeles por casilla). Luego `mina_lista.py` las agrega todas con sus reglas. Los rieles nuevos siguen la medida de `cueva_rieles`: ancho de vía 0.864 y radio 2.4.

## Opciones

- `--lado`: lado mayor en casillas. Un árbol mide de 3 a 4.4, una mesa 1.5, una silla 0.8.
- `--cat`: objeto, cosa, bosque, pueblo, edificio, castillo, mazmorra, cueva, cultivo, galaxia. Para una nueva, `--catnombre "Nieve"`.
- `--paso`: libre, dificil (terreno difícil), tope (no se pasa), muro (tampoco se ve a través), agua, puente, puerta, tronco (solo estorba el tronco), abismo (nadie pasa a pie; un `puente` puesto encima abre el paso).
- `--ppu 170`: en vez de `--lado`, los píxeles por casilla con que se dibujó; así todo queda a escala.
- `--sin-margen`: para tramos que van uno tras otro (rieles, pasarelas).
- `--arco`: puente o baranda curva; anota su forma real.
- `--altura`: 0 piso, 1 mueble, 2 encima de muebles, 3 pared, 4 copa de árbol o techo.
- `--mueve`: llega suelta a la mesa y el DM la puede desbloquear.
- `--luz 2.4 --color 96,176,255`: da luz.
- `--suelo`: textura de piso que se repite sin costuras.
- `--quitar id`: la borra. Los mapas que ya la usan dejan de mostrarla.

No cambiar el `id` de una pieza ya subida: los mapas guardados la buscan por ese nombre. Para mejorarla, repetir el comando con el mismo `id`.

## Trazos: lo que sigue la línea que dibujas

La herramienta **Caminos** del Taller (vías, alfombras largas, escaleras, puentes, caminos, barandas, abismos) y **Paredes > A mano** usan `taller/tiras.js`, `taller/malla.js` (los dobla con la tarjeta gráfica, sin cortes) y la carpeta `taller/tiras/`. Cada tipo es un tramo que se repite de izquierda a derecha y se dobla, más piezas sueltas (durmientes, tablas, postes) que se reparten sobre la línea.

Para agregar uno: dibuja su tramo en `3d/tiras.py` (`python3 tiras.py L 40 170 nombre`) o en `3d/alfombras.py`, agrega su línea en `tiras_lista.py` y corre `python3 tiras_lista.py`. Las paredes a mano salen solas de cada material.

Para que dos iguales se junten: `fun('tierra',4)` en vez de `dob(...)` hace una sola superficie con un suelo del Taller (tierra, arena); `une=1` corta donde se encuentran (adoquín, alfombras, puentes). La orilla de pasto sale de `3d/orla.py`.

Piezas de la paleta que valen como trazos y se funden con lo dibujado: rieles (tabla `RI`) y abismos (tabla `HO`), al principio de `taller/tiras.js`. En `RI` van sus líneas en casillas desde el centro de la pieza; con 0 la pieza se queda como imagen y solo se engancha por las puntas. `cruza=1` hace los cruces y desvíos de las vías; `hoyo=1` dibuja un abismo.

## Barcos

Los barcos son piezas completas: casco, cubiertas a varios niveles, escaleras, barandas y proa, con la cubierta libre. Cada barco grande tiene tres versiones: libre, con velas recogidas y a toda vela.

En `3d/`: `telas.py` (con `tela.c`) simula banderas y velas con viento y las guarda en `sim/`; `mar.py` tiene los materiales gastados; `barcos2.py` hace los barcos (hojas S1 a S6) y `cosas_mar.py` lo demás (hojas V, D y T). Orden: `python3 telas.py`, `python3 barcos2.py S1 28 112`, `python3 cosas_mar.py D 28 220`, y al final `barcos_lista.py` agrega todo con sus reglas. `barcos2.py` también escribe `out/cascos.json` con la borda y la cubierta de cada barco. El piso (hoja T) se guarda además como `t_cubG.png` y `t_cuboG.png`, y `t_cub.png` y `t_cubo.png` se reducen a 680 px para los trazos.

En la mesa los barcos (`borde`) y las balsas (`flota`) llegan sueltos y se llevan lo que tienen encima. `velas` dice qué pieza se muestra mientras navega y de dónde sale cada vela. `barcos_lista.py --reglas` cambia solo estas reglas, sin tocar las imágenes.

Una pieza o un trazo con `viejo` no aparece en las listas, pero los mapas que ya lo usan se siguen viendo.

El paso `casco` usa `borde` (líneas que nadie cruza a pie, salvo por un `puente` puesto encima) y `piso` (cubierta donde se camina aunque abajo haya agua). En los trazos, `punta='nave'` da la forma de barco y la capa `bordo` pone la borda alrededor.

## Naves espaciales y barcos de fantasía

En `3d/`: `nave.py` arma naves con cuartos, puertas y salidas (pide `cairo` y `shapely`); `astros.py` hace las naves, `mitos.py` los barcos de fantasía y `raros.py` los objetos. Orden: `python3 astros.py 20 0`, `python3 mitos.py 20 0`, `python3 raros.py 48 220`, y al final `python3 raros_lista.py`, que también pinta la versión con los motores encendidos (`_on`) y agrega todo con sus reglas. Para rehacer una sola pieza se pone su nombre al final: `python3 mitos.py 20 0 fantasma`.

`estela` dice qué deja una pieza al moverse en la mesa: `t` es el tipo (`motor`, `niebla`, `fuego`, `hielo`, `nube`, `hojas`, `magia`, `burbujas`), `c` el color, `agua` si además deja espuma en el agua y `m` las bocas de los motores (`[x, y, radio]` en casillas desde el centro de la pieza). Los dibujos de cada tipo están en `ESTI`, dentro de `index.html`.

## Robots gigantes

`3d/robot.py` tiene los modelos completos, con brazos y piernas que se mueven. `python3 robot.py 40 150` dibuja cada robot de pie y `python3 robot.py anima 16 100` dibuja en una sola hoja los 12 cuadros de caminar y los 11 de atacar. Al final, `python3 robots_lista.py` agrega todo. Para rehacer uno se pone su nombre al final (`asalto`, `asalto_b`...).

`anim` dice dónde está la hoja (`f`), cómo ataca (`t`: `bala`, `canon`, `pulso`, `golpe`, `tajo`, `rayo`), cuántas casillas avanza en dos pasos (`p`) y desde qué punto y en qué cuadro dispara (`m`). La mesa lee la hoja directo de `taller/extra`.
