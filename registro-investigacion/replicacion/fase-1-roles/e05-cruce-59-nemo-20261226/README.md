# Cotejo de 59 referencias impresas de los manuscritos NEMO

Seguimiento [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) y [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76). Corte de evidencia [#376](https://github.com/xiidigital/PartyRole-Spec/commit/5a6b06234ae5295d138d98449c507531161d44f2). Los dos manuscritos de autor están incluidos de forma parcial; sus originales íntegros están en custodia privada, no se reproducen aquí ni se declara equivalencia con las versiones editoriales.

Las bibliografías de W2749216932 (páginas físicas 13–14, 25 referencias) y SRC-0332 (páginas 17–18, 34 referencias) se transcribieron como **metadatos bibliográficos** por ordinal. Se cotejó que los 59 localizadores coinciden con el registro de #376: no son menciones del cuerpo ni recibos de un índice.

| Resultado del enlace | Apariciones |
|---|---:|
| Obra cotejada, manifestación no acreditada | 3 |
| Asociación probable con reserva explícita | 1 |
| No resuelta a catálogo o cohorte | 55 |
| Total | 59 |

Las tres coincidencias a nivel de obra son SRC-0332 ref. 11, tesis Guizzardi 2005 (SRC-029/SRC-0314, W2108234081); ref. 20, Masolo et al. 2004 (SRC-0002; W7250647378 consta D del mismo registro); ref. 31, Steimann 2000 (SRC-0001, W2038429440, DOI 10.1016/S0169-023X(00)00023-9). La variante Modeling/Modelling de Steimann está resuelta por la combinación de autor, año, revista, volumen, páginas y el registro saliente previo con DOI. En W2749216932 ref. 7, Guizzardi 2005 es una asociación probable con la tesis, no un enlace exacto: la forma del título (Modeling frente a Models) y la serie/institución no coinciden plenamente. Las tres obras de destino ya tienen I en etapa 2; ningún destino es una nueva inclusión. Se conserva la discrepancia de manifestación incluso en los tres enlaces de obra cotejados.

Las 55 referencias restantes no se vinculan por semejanza de título o tema ni se califican como exclusiones o como casos P resueltos. No se afirma cobertura de todas las citas del cuerpo, ni completitud de la ronda ni saturación. No se realizaron consultas nuevas. El expediente de insumos minimizados y su manifiesto se conserva por separado, sin duplicar el contenido de tablas ya versionadas; la tabla publicada recoge solo los 59 metadatos y evidencia de enlace. El manifiesto identifica las huellas de los dos originales en reserva y los cinco blobs de contraste consultables del corte.

## Reproducción

Desde la raíz del repositorio, ejecutar `python3 registro-investigacion/replicacion/fase-1-roles/e05-cruce-59-nemo-20261226/verificar.py`. El verificador es de solo lectura: identifica los blobs exactos, comprueba las huellas, ordinales y páginas, los estados y alias ya registrados, y separa explícitamente la asociación probable de los enlaces de obra. No pretende volver a transcribir los PDFs privados; la reproducción completa de esa lectura requiere las mismas copias autorizadas y sus SHA-256.

Se conservan 693/2.346 decisiones definitivas, 1.653 pendientes, 220 I globales, 182/220 recibos propios terminales de índice y censo 178/198; sin cambios del piloto, catálogo, decisiones ni recibos.
