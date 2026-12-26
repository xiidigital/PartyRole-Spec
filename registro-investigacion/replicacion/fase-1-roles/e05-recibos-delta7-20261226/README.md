# Adenda de cobertura: siete inclusiones posteriores al corte de 198 I

Seguimiento [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131). Corte base de selección: #362, `824e17c273d4f46af911e11d7c2f78f6459c8319`. La comparación exacta del piloto de 205 I con las 198 identidades del censo #356 conserva las 198 claves y delimita siete incorporaciones. En los 37 manifiestos, registros de semillas, matrices y libros de recibos inspeccionados no se acreditó un recibo terminal propio adicional. Se comprobó el inventario de rutas de 41 directorios de citas y recibos del árbol exacto (564 archivos; ningún nombre de archivo contiene los W/SRC controlados del delta); este control nominal no equivale a inspección de todo su contenido. El cruce de contenido se limita a los 37 objetos del manifiesto.

| Nueva I | W controlado | Resultado acotado |
|---|---|---|
| W3003391406 / SRC-0012 | W3003391406 | Citante incidental de R1; no recibo propio. |
| SRC-0179 | No acreditado | DOI exacto, sin W propio en las anclas inspeccionadas. |
| SRC-0190 | No acreditado | Identidad bibliográfica sin W propio en las anclas inspeccionadas. |
| W2098162728 / SRC-0011 | W2098162728 | Sin recibo propio terminal acreditado en las anclas. |
| W2166117557 / SRC-0013 | W2166117557 | Control bibliográfico del manuscrito; no equivalencia editorial ni recibo propio. |
| W3003503245 / SRC-0014 | W3003503245 | Citante incidental de R1; no recibo propio. |
| SRC-029 / SRC-0314 | W2108234081 | Gestión histórica offline con P, anterior a su I; no recibo terminal. |

Los dos citantes se localizan en la respuesta de R1 y la tercera mención en la matriz histórica #299. La adenda de alias del censo ya distingue 9 reservas con W conocido y 11 sin W. El delta añade cinco controles W y dos sin W propio inequívoco. No se traslada el estado P histórico de SRC-029 a su selección vigente.

El corte histórico se conserva en **178/198**, con veinte reservas. De las 205 I globales del nuevo corte, se reconocen esos 178 recibos terminales y 27 sin recibo terminal acreditado en las anclas examinadas (14 con W controlado, 13 sin W exacto; entre los primeros sigue un intento desconocido). Este agregado es documental, no una afirmación de inexistencia universal de recibos, no se infieren ceros y no constituyen decisiones de selección. No hay consulta nueva.

## Reproducir

Desde una copia local del commit #362 con sus objetos versionados, ejecutar:

    python conciliar.py --snapshot-dir RUTA_SNAPSHOT_362
    sha256sum -c SHA256SUMS

El script verifica los blobs de piloto, censo y adenda de alias, las 37 anclas por tamaño y SHA Git, los tres punteros y la disjunción del delta frente al censo histórico. Dos regeneraciones del CSV fueron byte a byte idénticas. El inventario de rutas conserva los 564 nombres, tamaños y blobs y las 41 raíces inspeccionadas. El manifiesto fija cada objeto revisado; no se replica contenido de los objetos ni original restringido.
