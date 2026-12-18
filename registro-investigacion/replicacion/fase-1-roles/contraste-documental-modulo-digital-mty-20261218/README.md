# Contraste documental: cuenta, rol, asignación y traza en Módulo Digital Mty

[PR-10 / #29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · Contraste complementario al [control sintético #201](https://github.com/xiidigital/PartyRole-Spec/pull/201), que se mantiene sin cambios. Cotejo: **18 de diciembre de 2026**. Leí el texto indexado de los documentos municipales oficiales y comprobé los localizadores impresos; no guardé copias ni hice una comprobación visual del manual. Este caso dirigido no forma parte de una búsqueda bibliográfica ni de su recuento.

| Distinción | Fuente pública y localizador | Qué sostiene y qué no |
|---|---|---|
| Baja de cuenta frente a reasignación | [Manual M-SIG-GOD-02, v01, 30/05/2024, §6.1.2, pp. 9–10](https://www.monterrey.gob.mx/pdf/new/Manuales/SIGA/M_SIG_GOD_02_Manual_de_Gestion_de_Usuarios_para_la_Plataforma_Modulo_Digital_Mty.pdf#page=9) | El flujo distingue desasignar a quien sale, reasignar en su caso trabajo en trámite a una persona con cuenta y tramitar la baja. Mantiene visibles acciones anteriores. Reasignar el trabajo pendiente no equivale a atribuir al reemplazo las acciones anteriores. |
| Corrección de datos frente a creación de otra cuenta | [Manual, §6.1.3, pp. 11–12](https://www.monterrey.gob.mx/pdf/new/Manuales/SIGA/M_SIG_GOD_02_Manual_de_Gestion_de_Usuarios_para_la_Plataforma_Modulo_Digital_Mty.pdf#page=11) | El manual distingue editar ciertos datos o el rol y el caso de un correo incorrecto, que requiere dar de alta al usuario de nuevo. El texto no garantiza que en esa segunda ruta se preserven o transfieran las asignaciones o el historial. No se infiere una nueva persona por el solo cambio de cuenta. |
| Configuración de permisos frente a asignación de trabajo | [Manual, §§6.2.2–6.2.3, pp. 15–19](https://www.monterrey.gob.mx/pdf/new/Manuales/SIGA/M_SIG_GOD_02_Manual_de_Gestion_de_Usuarios_para_la_Plataforma_Modulo_Digital_Mty.pdf#page=16) y [Lineamiento L-SIG-GGD-04, v01, 30/04/2024, §5.3, p. 15](https://www.monterrey.gob.mx/pdf/new/Lineamientos/SIGA/L_SIG_GGD_04_Lineamiento_de_la_Ventanilla_Digital.pdf#page=15) | El manual distingue el rol y la dependencia o módulo de la asignación de trabajo a una persona en etapas. Cambiar permisos del rol no demuestra que cambió una asignación particular. El lineamiento remite al manual para cuentas, roles y permisos; no convierte un permiso técnico en prueba de competencia jurídica. |
| Acción frente a registro | [Lineamiento, §5.1.2, p. 11](https://www.monterrey.gob.mx/pdf/new/Lineamientos/SIGA/L_SIG_GGD_04_Lineamiento_de_la_Ventanilla_Digital.pdf#page=11) y [§5.7, p. 19](https://www.monterrey.gob.mx/pdf/new/Lineamientos/SIGA/L_SIG_GGD_04_Lineamiento_de_la_Ventanilla_Digital.pdf#page=19) | Pide trazabilidad electrónica y registro cronológico de acciones sobre el trámite. Una obligación de registro no es un registro observado ni prueba que se ejecutó o que fue válido un acto concreto. |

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

## Conservación y límites del cotejo

Los dos archivos se publican en el dominio oficial. El manual M-SIG-GOD-02 declara versión 01, emisión 30/05/2024 y 30 páginas; el lineamiento L-SIG-GGD-04 declara versión 01, emisión 30/04/2024 y 32 páginas. Los controles de cambios de sus últimas páginas registran creación del documento, no un histórico público de copias. Los datos de versión y extensión provienen del texto extraído; no se verificó integridad visual ni se calculó huella de esos PDF.

El [portal municipal de transparencia, art. 95(I)](https://www.monterrey.gob.mx/transparencia/Oficial_/Transparencia.html) incluye los manuales en el marco normativo vigente. Esta referencia respalda la publicación de normativa vigente, no acredita que el portal conserve las copias exactas de 2024 tras un reemplazo. Las reglas de conservación de expedientes del lineamiento se aplican a los trámites, no autorizan redistribuir el propio lineamiento. No se verificó un historial municipal que fije esas dos versiones ni una licencia explícita de republicación. Se mantienen los localizadores oficiales y queda abierta la conservación reproducible.
