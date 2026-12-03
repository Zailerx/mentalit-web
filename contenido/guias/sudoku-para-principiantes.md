---
titulo: Sudoku para principiantes: cómo resolverlo paso a paso
seo_titulo: Cómo resolver un sudoku paso a paso: guía para principiantes
descripcion: Aprende a resolver un sudoku paso a paso: las 4 técnicas básicas con ejercicios y sudokus de 4×4 y 6×6 para practicar aquí mismo.
entradilla: El sudoku es un pasatiempo de lógica: rellenas una cuadrícula para que cada fila, columna y bloque tenga todos los números sin repetir. No hace falta saber matemáticas ni adivinar, solo descartar. Abajo tienes sudokus fáciles de 4×4 y 6×6 para jugar aquí mismo, uno resuelto paso a paso contigo y las 4 técnicas básicas con ejercicios.
fecha: 2026-10-30
categoria: Lógica
relacionadas: juegos-mentales-para-adultos, ejercicios-atencion-concentracion-adultos, memoria-a-corto-plazo-ejercicios
fuentes:
  - McGuire, Tugemann y Civario (2012). There is no 16-Clue Sudoku: Solving the Sudoku Minimum Number of Clues Problem. arXiv | https://arxiv.org/abs/1201.0749
  - Nippon.com. Kaji Maki, el padre del «sudoku»: el hombre que cambió los pasatiempos del mundo | https://www.nippon.com/es/japan-topics/g01191/
---

Si nunca has terminado un sudoku, empieza por los pequeños: un 4×4 o un 6×6 usa las mismas reglas y técnicas que el 9×9 de los periódicos, pero se resuelve en minutos. Cuando domines las técnicas, tienes sudokus de 9×9 muy fáciles, fáciles y de nivel medio, también para imprimir, en nuestro [sudoku fácil online](../../herramientas/sudoku-facil/).

## Las reglas del sudoku en 30 segundos

Un sudoku clásico es una cuadrícula de 9×9 dividida en nueve bloques de 3×3. Algunas casillas ya traen un número: son las pistas. Tienes que rellenar el resto con los números del 1 al 9 de forma que:

1. Cada **fila** tenga los nueve números, sin repetir.
2. Cada **columna** tenga los nueve números, sin repetir.
3. Cada **bloque** de 3×3 tenga los nueve números, sin repetir.

Los números no se suman ni se restan: podrían ser letras o colores. Un sudoku bien hecho tiene una sola solución, a la que se llega razonando.

En los sudokus pequeños cambia solo el tamaño: en el 4×4 usas del 1 al 4 y los bloques son de 2×2; en el 6×6, del 1 al 6 y bloques de 2×3.

## Un sudoku fácil resuelto paso a paso

Antes de ver las técnicas, resuelve este 4×4 conmigo. Contesta cada pregunta y comprueba; si dudas, abre la explicación.

| · | · | 4 | · |
|---|---|---|---|
| 4 | · | 3 | 2 |
| · | · | 1 | · |
| · | 3 | · | · |

:::ejercicio 4 minutos

## Resuélvelo casilla a casilla

Las filas se cuentan de arriba abajo y las columnas de izquierda a derecha.

:::preguntas
Paso 1. Fila 2, columna 2 = 1
Paso 2. Fila 1, columna 2 = 2
Paso 3. Fila 1, columna 1 = 3
Paso 4. Fila 1, columna 4 = 1
Paso 5. Fila 4, columna 4 = 4
Paso 6. Fila 3, columna 4 = 3
Paso 7. Fila 3, columna 1 = 2
Paso 8. Fila 3, columna 2 = 4
Paso 9. Fila 4, columna 1 = 1
Paso 10. Fila 4, columna 3 = 2
:::

:::solucion
1. **1.** A la fila 2 (4 · 3 2) solo le falta el 1.
2. **2.** En el bloque de arriba a la izquierda faltan el 2 y el 3. La columna 2 ya tiene un 3 (abajo), así que ahí va el 2.
3. **3.** Es el último hueco de ese bloque.
4. **1.** La fila 1 ya tiene 3, 2 y 4.
5. **4.** A la columna 4 le faltan el 3 y el 4. La fila 4 ya tiene un 3, así que ahí va el 4.
6. **3.** Último hueco de la columna 4.
7. **2.** A la fila 3 le faltan el 2 y el 4. La columna 1 ya tiene un 4, así que ahí va el 2.
8. **4.** Último hueco de la fila 3.
9. **1.** La columna 1 tiene 3, 4 y 2.
10. **2.** Último hueco de la fila 4.

La solución completa es: 3 2 4 1 / 4 1 3 2 / 2 4 1 3 / 1 3 2 4. Fíjate en que nunca has adivinado: cada número sale de descartar.
:::

:::

## Técnica 1: el último hueco

Es la más sencilla. Si a una fila, columna o bloque solo le falta un número, ese número va en la casilla vacía. Parece obvio, pero al principio se escapan muchos, sobre todo al final de la partida, cuando la cuadrícula está casi llena.

:::ejercicio 2 minutos

## Encuentra el número que falta

Cada línea es una fila de un sudoku de 9×9. El punto es la casilla vacía. Escribe qué número va en ella.

:::preguntas
5 3 · 7 9 1 8 2 6 = 4
8 · 1 6 4 9 7 3 2 = 5
2 6 4 9 · 3 1 5 8 = 7
9 7 3 1 8 5 · 4 2 = 6
:::

:::solucion
- **4**: la fila tiene 1, 2, 3, 5, 6, 7, 8 y 9.
- **5**: tiene 1, 2, 3, 4, 6, 7, 8 y 9.
- **7**: tiene 1, 2, 3, 4, 5, 6, 8 y 9.
- **6**: tiene 1, 2, 3, 4, 5, 7, 8 y 9.

Truco: repasa del 1 al 9 en orden, en vez de mirar los números como salen. Así no te saltas ninguno.
:::

:::

## Técnica 2: mirar en cruz (la casilla donde solo cabe uno)

Elige una casilla vacía y mira tres cosas: su fila, su columna y su bloque. Tacha mentalmente todos los números que ya aparecen ahí. Si solo queda uno posible, ya lo tienes.

:::ejercicio 2 minutos

## ¿Qué número va en la casilla «?»

Sudoku de 4×4 (números del 1 al 4, bloques de 2×2). Fíjate solo en la casilla marcada.

| ? | · | 3 | · |
|---|---|---|---|
| · | 4 | · | · |
| 2 | · | · | · |
| · | · | · | · |

:::preguntas
Número de la casilla «?» = 1
:::

:::solucion
**El 1.** En su fila ya está el 3. En su columna, el 2. En su bloque (el de arriba a la izquierda), el 4. Del 1 al 4 solo queda el 1.
:::

:::

## Técnica 3: el número que solo cabe en un sitio

Ahora al revés: en vez de elegir una casilla, eliges un número y un bloque. Te preguntas: «¿dónde puede ir el 1 en este bloque?». Mira qué filas y columnas ya tienen un 1 y descarta esas casillas. Si solo queda una libre, el 1 va ahí.

Es la técnica que más avanza en los sudokus fáciles y medios. Funciona igual con filas y columnas: «¿dónde puede ir el 7 en esta fila?».

:::ejercicio 2 minutos

## ¿Dónde va el 1?

Sudoku de 4×4. Busca la casilla del bloque de arriba a la izquierda (filas 1 y 2, columnas 1 y 2) donde tiene que ir el 1.

| · | · | · | 1 |
|---|---|---|---|
| · | · | · | · |
| 1 | · | · | · |
| · | · | · | · |

:::preguntas
¿En qué fila va el 1? = 2
¿En qué columna va el 1? = 2
:::

:::solucion
**Fila 2, columna 2.** La fila 1 ya tiene un 1 (en la columna 4), así que el 1 del bloque no puede ir arriba. La columna 1 también tiene un 1 (en la fila 3), así que no puede ir a la izquierda. De las cuatro casillas del bloque solo queda la de la fila 2, columna 2.
:::

:::

Practica las dos técnicas con este primer sudoku completo. Empieza por los números que más se repiten en la cuadrícula: suelen ser los más fáciles de colocar.

:::ejercicio 5 minutos

## Tu primer sudoku de 4×4

Usa las técnicas 2 y 3. Si te atascas, pulsa Pista.

:::sudoku
1 . . .
. 4 . .
3 2 . .
4 . . 2
:::

:::

{{cta logica}}

## Técnica 4: apuntar candidatos cuando te atascas

En los sudokus más difíciles llega un momento en que ninguna casilla tiene un solo número posible. Entonces se apuntan los **candidatos**: en cada casilla vacía escribes, en pequeño, los números que todavía podrían ir. Al ir colocando números, borras candidatos, y aparecen casillas con uno solo.

Un caso que se repite mucho son las **parejas**: si dos casillas de la misma fila solo admiten el 2 y el 5, esos dos números van ahí (aunque aún no sepas en qué orden). Puedes quitar el 2 y el 5 de las demás casillas de esa fila.

:::ejercicio 3 minutos

## Razona con candidatos

En una fila de un sudoku de 6×6 quedan tres casillas vacías, A, B y C, y faltan el **1**, el **3** y el **4**. Sabes que:

- En la columna de A ya hay un 1.
- En el bloque de B ya hay un 1 y un 3.
- C no tiene ninguna limitación más.

:::preguntas
¿Qué número va en B? = 4
¿Qué número va en A? = 3
¿Qué número va en C? = 1
:::

:::solucion
- **B = 4.** De los que faltan (1, 3 y 4), su bloque ya tiene el 1 y el 3. Solo queda el 4.
- **A = 3.** Con el 4 colocado, quedan el 1 y el 3. A no puede ser 1 porque su columna ya lo tiene.
- **C = 1.** Es el último hueco de la fila.

Fíjate en el orden: empiezas por la casilla con menos candidatos y cada número que colocas resuelve el siguiente.
:::

:::

## Cómo resolver un sudoku paso a paso: la rutina

Cuando te pongas con un sudoku de 9×9, sigue siempre el mismo orden:

1. **Recorre los números del 1 al 9.** Para cada uno, mira bloque por bloque dónde puede ir (técnica 3). Es la pasada que más casillas rellena.
2. **Busca filas, columnas y bloques casi llenos.** Los que tienen 7 u 8 números suelen salir con el último hueco o mirando en cruz (técnicas 1 y 2).
3. **Vuelve al paso 1.** Cada número nuevo abre otras posibilidades. Repite hasta que una vuelta completa no añada nada.
4. **Solo entonces, apunta candidatos** en las casillas vacías y busca las que tienen uno solo o las parejas (técnica 4).
5. **No adivines.** Si pones un número «a ver si cuadra» y te equivocas, el error aparece muchas casillas después y cuesta encontrarlo. Si no sabes qué número va, sigue buscando en otra parte de la cuadrícula.

Los errores típicos de quien empieza son tres: no comprobar el bloque al mirar en cruz, apuntar candidatos desde el principio (es lento y agobia) y no borrarlos cuando colocas un número.

## Qué hace que un sudoku sea fácil

Un sudoku fácil o sencillo es el que se resuelve solo con las técnicas 1, 2 y 3: en todo momento hay alguna casilla con un único número posible. Depende más de qué técnicas pide que de cuántas pistas trae.

Para empezar de cero, el orden que mejor funciona es: dos o tres sudokus de 4×4, luego 6×6 y, cuando los 6×6 te salgan sin candidatos, el 9×9 fácil. El 4×4 también es buena puerta de entrada para niños que ya conocen los números del 1 al 4.

:::ejercicio 4 minutos

## Sudoku sencillo de 4×4

Otro para coger soltura. Empieza por la fila 4: ya tiene dos números.

:::sudoku
. 3 4 .
. 1 . .
3 . . .
1 2 . .
:::

:::

## Sube de nivel: dos sudokus de 6×6

Los bloques son de 2 filas por 3 columnas. Aplica la rutina: primero recorre los números del 1 al 6 bloque por bloque y después busca las filas y columnas más llenas.

:::ejercicio 8 minutos

## Sudoku 6×6 número 1

:::sudoku
. 1 . . . 5
6 2 5 . . .
. . . 2 . 3
. 5 3 1 . .
. . . . 3 .
. . . 4 6 2
:::

:::

:::ejercicio 10 minutos

## Sudoku 6×6 número 2

Un poco más difícil: aquí te tocará apuntar algún candidato.

:::sudoku
. . 4 . . 5
. 1 . 3 . .
2 . 6 . 5 3
. . . 2 . .
. . 1 5 . .
. 3 . . 6 1
:::

:::

Si te gustan los retos de lógica con números, prueba las [series numéricas](../../herramientas/series-numericas/), los acertijos de [juegos mentales para adultos](../juegos-mentales-para-adultos/) o estos [ejercicios de lógica para adultos](../ejercicios-de-logica-para-adultos/), con otro sudoku de 6×6. Para la visión espacial, tienes [ejercicios de rotación mental](../rotacion-mental-ejercicios/).

## Preguntas frecuentes

### ¿Hace falta saber matemáticas para jugar al sudoku?

No. No se hacen cuentas: los números solo sirven como símbolos distintos. Lo que se entrena es la lógica y la paciencia para descartar.

### ¿Cuántas pistas necesita un sudoku como mínimo?

Diecisiete. En 2012, un equipo de matemáticos comprobó con una búsqueda exhaustiva por ordenador que no existe ningún sudoku de 9×9 con 16 pistas y solución única.

### ¿De dónde viene el sudoku?

Lo inventó el estadounidense Howard Garns con el nombre de *Number Place*. El editor japonés Kaji Maki lo publicó en su revista Nikoli en 1984 y le puso el nombre de sudoku.

### ¿El sudoku es bueno para la memoria?

Es un buen ejercicio de lógica y de atención sostenida, pero no hay pruebas de que mejore la memoria en general: lo que más mejora es tu habilidad con el sudoku. Si quieres trabajar la memoria, combínalo con ejercicios específicos, como los de [memoria a corto plazo](../memoria-a-corto-plazo-ejercicios/).

### ¿Dónde puedo seguir practicando?

Con los cuatro sudokus jugables de esta página ya tienes para un rato. Si quieres jugar desde el iPhone o el iPad, Mentalit incluye sudoku entre sus más de 40 juegos, con seis niveles de dificultad, de Suave a Extremo, y un entrenamiento diario de cuatro juegos.
