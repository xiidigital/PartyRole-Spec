# E-05 · Reservas de citas propias tras #413

El censo de 289 inclusiones contiene 272 recibos entrantes terminales y 273 listas salientes. Las 16 inclusiones sin lista son un subconjunto de las 17 sin recibo terminal. Se cuentan 17 identidades y 33 carencias de campo. No se acreditó ninguna consulta inédita que pueda ejecutarse en el ámbito vigente. No hubo llamadas bibliográficas, sustituciones de identidad, solicitudes de continuación ni cambios en el repositorio.

## Identidades y campos

* Catorce inclusiones carecen de W propia inequívoca para ambas direcciones. El detalle individual figura en reservas-17.csv. El contraste de DOI y título normalizado contra las 9.055 obras de los dos tramos de metadatos dio una coincidencia en el lote 24. W187814336 corresponde a la edición publicada asociada a SRC-0291. La copia incluida es un manuscrito aceptado institucional. Se conserva la reserva de versión. Tampoco se transfieren las cuatro W relacionadas documentadas previamente. La comparación complementaria con las páginas saneadas de las siete incorporaciones no aportó otra coincidencia. Esta comprobación complementaria privada queda fuera de la reproducción pública.
* SRC-0293, W4381888725. El registro de recibos-w338 acredita un intento de consulta de citantes y un fallo de guardado. Se desconocen el estado HTTP y el cuerpo. La selección de referenced_works para los citantes no equivale a la lista del libro. La bibliografía selecta impresa tampoco equivale al campo del índice. El recibo del capítulo W4381888338 permanece separado.
* SRC-0145, W50216991. El primer registro de recibos-9-estado.json documenta el HTTP 429 de la consulta entrante. La posterior recuperación de otras ocho semillas no cubre esta obra.
* SRC-0314, clave de piloto SRC-029, W2108234081. La página 1, de tamaño 100, devolvió 100 de 1.361 registros declarados con paginación numérica. Quedaron 1.261 sin observar a ese corte. No hay cursor opaco. Una página posterior sería continuación del mismo campo y requiere un ámbito diferente. No repetir la primera página. Las 219 referencias de salida ya constan en dos capturas históricas.

## Alcance de las reservas

campos-bloqueados.csv separa dos campos referenced_works sin intento propio localizado en las W exactas. El código base.py de e05-salientes-231w-20261227 y su censo excluyen expresamente ambas W. No se infiere que el impedimento entrante sea prueba de un intento saliente. Tampoco se infiere autorización para consultar esos campos. La cola ejecutable contiene cero líneas. No hay evidencia de que los tres casos con W sean bloqueos por privacidad. Los lotes retenidos de otros trabajos no se reabrieron. Ninguna ausencia se interpreta como cero, cierre científico ni exclusión E-05.

## Trazabilidad y repetición

El objeto de integración 63ba2db6e965ffa579d300f14a7e34d1c18ec81c no estaba en la copia local. Se utilizó exclusivamente la cabeza revisada 19379adacd7490c4e023a47e3b04d973aad4eeae y su árbol 050d68b89d30e335ed4144093a979eaee06b742f, con equivalencia de la integración informada por coordinación. El verificador exige ese árbol, las 289 claves del piloto y la correspondencia de las coberturas de 279, tres, seis y una inclusiones. La reproducción necesita historia Git completa para los objetos de evidencia de las 14 reservas.

    python3 -B verificar.py /ruta/del/repositorio
    python3 -B rastrear.py /ruta/del/repositorio > cotejo.csv
    cmp historial.csv cotejo.csv

El rastreo complementario cubre 30.499 objetos de archivo y commit alcanzables desde la cabeza, incluidos ZIP y gzip. Busca únicamente las tres W exactas y los dos DOI de catálogo asociados. Los 374 indicios incluyen versiones sucesivas y coapariciones, no 374 consultas. CITES y SINGLETON señalan cadenas de ruta, incluidas URL internas del proveedor y una ruta Crossref. COOCURRENCIA significa que aparece referenced_works en el mismo objeto. La atribución se hizo por contexto del registro. No se infiere ausencia universal fuera de la evidencia disponible, ni se utilizó reconocimiento óptico. La tabla de reservas documenta el fundamento específico y los localizadores. Los hashes de los insumos se conservan en manifest.json y los de entrega en SHA256SUMS.
