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

## Opciones

- `--lado`: lado mayor en casillas. Un árbol mide de 3 a 4.4, una mesa 1.5, una silla 0.8.
- `--cat`: objeto, cosa, bosque, pueblo, edificio, castillo, mazmorra, cueva, cultivo, galaxia. Para una nueva, `--catnombre "Nieve"`.
- `--paso`: libre, dificil (terreno difícil), tope (no se pasa), muro (tampoco se ve a través), agua, puente, puerta, tronco (solo estorba el tronco).
- `--altura`: 0 piso, 1 mueble, 2 encima de muebles, 3 pared, 4 copa de árbol o techo.
- `--mueve`: llega suelta a la mesa y el DM la puede desbloquear.
- `--luz 2.4 --color 96,176,255`: da luz.
- `--suelo`: textura de piso que se repite sin costuras.
- `--quitar id`: la borra. Los mapas que ya la usan dejan de mostrarla.

No cambiar el `id` de una pieza ya subida: los mapas guardados la buscan por ese nombre. Para mejorarla, repetir el comando con el mismo `id`.
