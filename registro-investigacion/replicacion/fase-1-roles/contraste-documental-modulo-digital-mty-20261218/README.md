# Contraste documental: cuenta, rol, asignación y traza en Módulo Digital Mty

[PR-10 / #29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · Contraste complementario al [control sintético #201](https://github.com/xiidigital/PartyRole-Spec/pull/201), que se mantiene sin cambios. Primer cotejo: **18 de diciembre de 2026**, a partir de texto indexado. Cotejo PDF de copias recuperadas desde las mismas URL oficiales: **24 de diciembre de 2026**. La lectura inicial no dejó bytes ni hash para comparar; por ello no afirmo identidad binaria con aquella captura. Este caso dirigido no forma parte de una búsqueda bibliográfica ni de su recuento.

| Distinción | Fuente pública y localizador | Qué sostiene y qué no |
|---|---|---|
| Baja de cuenta frente a reasignación | [Manual M-SIG-GOD-02, v01, 30/05/2024, §6.1.2, pp. 9–10](https://www.monterrey.gob.mx/pdf/new/Manuales/SIGA/M_SIG_GOD_02_Manual_de_Gestion_de_Usuarios_para_la_Plataforma_Modulo_Digital_Mty.pdf#page=9) | El flujo distingue desasignar a quien sale, reasignar en su caso trabajo en trámite a una persona con cuenta y tramitar la baja. Mantiene visibles acciones anteriores. Reasignar el trabajo pendiente no equivale a atribuir al reemplazo las acciones anteriores. |
| Corrección de datos frente a creación de otra cuenta | [Manual, §6.1.3, hojas PDF 11–12](https://www.monterrey.gob.mx/pdf/new/Manuales/SIGA/M_SIG_GOD_02_Manual_de_Gestion_de_Usuarios_para_la_Plataforma_Modulo_Digital_Mty.pdf#page=11) | La §6.1.3 indica que el nombre y rol pueden cambiarse, no el correo; si el correo registrado es erróneo, el procedimiento elimina la cuenta e inicia su registro desde cero. No se especifica si asignaciones o historial se transfieren. No se infiere una nueva persona por el solo cambio de cuenta. |
| Configuración de permisos frente a asignación de trabajo | [Manual, §6.2, hojas PDF 15–19](https://www.monterrey.gob.mx/pdf/new/Manuales/SIGA/M_SIG_GOD_02_Manual_de_Gestion_de_Usuarios_para_la_Plataforma_Modulo_Digital_Mty.pdf#page=15) y [Lineamiento, §5.3, hoja PDF 15](https://www.monterrey.gob.mx/pdf/new/Lineamientos/SIGA/L_SIG_GGD_04_Lineamiento_de_la_Ventanilla_Digital.pdf#page=15) | La §6.2 describe roles como conjuntos de permisos asignados según atribuciones, y distingue su configuración de la asignación posterior de personas a etapas. El §5.3 asigna cuentas a Sujetos Obligados de acuerdo con atribuciones y remite la gestión de usuarios, roles y permisos al manual. Cambiar permisos no prueba que cambió una asignación particular ni que hubo un acto válido. |
| Acción frente a registro | [Lineamiento, §5.1.2, hoja PDF 11, y §5.7, hoja PDF 19](https://www.monterrey.gob.mx/pdf/new/Lineamientos/SIGA/L_SIG_GGD_04_Lineamiento_de_la_Ventanilla_Digital.pdf#page=11) | La §5.1.2 define el expediente digital y dice que las acciones en él deben dejar un registro trazable electrónicamente; §5.7 establece elementos de trazabilidad y seguimiento cronológico. Una regla de registro no es un registro observado ni prueba la ejecución o validez de un acto concreto. |

```mermaid
flowchart LR
  C["Cuenta"] -. "no equivale a" .-> P["Persona"]
  R["Rol y permisos por área o módulo"] -. "no implican" .-> A["Asignación a etapa o trabajo"]
  B["Baja o relevo"] --> D["Desasignar y, si procede, reasignar trabajo abierto"]
  D -. "no reatribuye" .-> H["Acciones anteriores"]
  E["Acción en el expediente"] --> T["Registro trazable exigido"]
  T -. "la exigencia no demuestra" .-> O["Acto concreto observado"]
```

**Aporte a #29.** RQ-03: separa persona, cuenta, permisos, asignación y acción. RQ-04/RQ-05: permite contrastar el alcance del permiso y qué debe conservarse al reasignar. RQ-06: complementa #201, pero el manual no define cualificación como el control sintético y no lo equiparo con un tipo ontológico. El mismo identificador de rol no basta para trasladar una asignación y la nueva cuenta no prueba continuidad. Para probar un caso real harían falta, además, una asignación o un instrumento identificable, su alcance y período, y evidencia independiente del acto y de su atribución. No se consultaron expedientes ni datos de la plataforma; no se altera el protocolo ni se cierra #29.

## Custodia, reproducibilidad y límites

Las copias oficiales fueron recuperadas el 24 de diciembre de 2026, ambas con HTTP 200, desde las URL ya citadas. La ficha pública [custodia-privada.csv](custodia-privada.csv) registra versión declarada, URL, tamaño, SHA-256 y localizadores de cada PDF. Los archivos se mantienen en custodia privada de investigación, fuera del repositorio; no se incluyeron ni se publican. La descarga desde el portal oficial acredita el origen público de esos bytes, no una licencia de redistribución. No se afirma que la normativa conceda una licencia ni que el hash actual corresponda a la lectura indexada del 18 de diciembre, que no conservó binario.

Para reproducir el cotejo, obtener las dos URL de la ficha desde el portal municipal y conservar cada PDF únicamente en un directorio privado del investigador. Comparar tamaño y SHA-256 con el CSV; después extraer las hojas PDF señaladas con `pdftotext -f N -l N -layout ARCHIVO -` y verificar el encabezado de versión, fecha y número de hoja. No guardar esos archivos bajo el checkout ni incorporarlos a Git. Los hashes son huellas de las copias actuales, no evidencia de un depósito histórico municipal.

La [página de transparencia municipal, art. 95(I)](https://www.monterrey.gob.mx/transparencia/Oficial_/Transparencia.html) presenta el marco normativo vigente, pero no fija las copias exactas de 2024. No se observaron expedientes ni actos reales, y no se afirma validación del sistema. El contraste conserva su alcance documental. La copia privada satisface la custodia de trabajo autorizada para esta revisión; la publicación de los PDF en `ref/pub/` permanece excluida por no haberse acreditado permiso de redistribución.
