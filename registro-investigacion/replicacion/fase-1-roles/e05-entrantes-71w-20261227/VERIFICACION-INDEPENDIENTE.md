# Comprobación independiente de coordinación

Se comprobó el paquete original entregado, 98 archivos, con SHA-256 de ZIP `de573506a9828d06de49596c927cf30881ca1780864a104e08ac6faaff686c4e`. La copia de custodia separada se verificó por SHA-256 y estructura sin incorporarla al repositorio. Los 75 insumos de la base #397 se materializaron a partir de blobs exactos: seis copias ya conservadas con hash comprobado y 69 objetos verificados en el repositorio autorizado. Todos coinciden con las huellas de insumos.json. No se ejecutó un capturador ni se efectuaron otras consultas bibliográficas.

`verificar-materializado.py` utiliza los mismos módulos de reconstrucción del paquete congelado, sustituyendo exclusivamente la lectura de la base por rutas locales con SHA-256 validada. Compara byte a byte todas las salidas, comprueba SHA256SUMS original y ejecuta los diez controles negativos. Con una materialización exacta de los archivos de `insumos.json`, y opcionalmente la custodia privada a la que se tenga acceso autorizado:

```sh
python3 -B verificar-materializado.py --base /ruta/a/base-exacta
python3 -B verificar-materializado.py --base /ruta/a/base-exacta --custodia /ruta/a/custodia-privada
```

Se hicieron dos corridas con la custodia privada y los insumos exactos, obteniendo resultado idéntico. `verificacion-materializada.json` conserva el resultado de esta comprobación, no los cuerpos ni los datos de custodia. No se publican identificadores de custodia privada. Las dos modalidades del verificador no reejecutan ninguna consulta.

**Resultado:** 71 recibos terminales distintos, 80 páginas, 1.845 pares dirigidos, 1.828 citantes distintos, 14 ceros explícitos de la respuesta filtrada y 25 reservas intactas. El cotejo de coincidencias deja 70 citantes vinculados al saldo de #397, incluidas dos A; ninguna se adjudica por esta ronda. 253/278 terminales proyectados, 96→25 sin acreditación; el piloto y catálogo permanecen iguales. No se declara saturación o cierre científico.
