# Segunda etapa dirigida de tres candidatas P de R1

**Fecha de cotejo:** 2026-12-19 (CDMX).  
**Responsable:** Codex / `cesarbenjamindotnet` (identidad verificada).  
**Base:** `main` `525fe2c770ea42ffb46386883edc3d9c81fa900b`.  
**R1 fijado:** [PR #181](https://github.com/xiidigital/PartyRole-Spec/pull/181), datos de `12155fd4f7fa385188fa05d01e09eb8a8ab04c5c`, `cribado-163-obras.csv` (blob `24dcbaa73dcc914e91d74dde736f712424c98393`).  
**Protocolo:** [E-05 y criterios de selección](https://github.com/xiidigital/PartyRole-Spec/blob/main/01-protocolo-investigacion/protocolo-investigacion.md).  
**Alcance:** lectura dirigida de tres obras con etiqueta histórica R1 `P`. Esta nota agrega evidencia textual y recomienda continuar su evaluación; **no cambia filas históricas, no determina inclusión consolidada, no ratifica E-08 ni afirma conformidad**.

## Trazabilidad y cruce

Las tres obras aparecen como citantes de la semilla R1 Loebe 2007, W2121939662 / DOI 10.3233/apo-2007-031. Sus pares semilla–obra permanecen separados. Toyoshima, W4206325157 / DOI 10.3233/faia210371, aparece también con SRC-0003 en el [crosswalk R1–R2 fijado en #184](https://github.com/xiidigital/PartyRole-Spec/blob/465404299015010c2c24b6c63ab327fb311614a5/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r2-20261218/crosswalk-181.csv) (blob `57aa38bc42354ffa011df8b70361ffb7bfe75396`). Es **una obra** con dos relaciones de procedencia. No se hereda una decisión entre los pares.

| ID / DOI / obra | Fuente cotejada, identidad y nivel | Aporte textual para la evaluación | Recomendación y límite |
|---|---|---|---|
| **W2213201536** · 10.1007/978-3-642-33876-2_21 · *A Model of Derived Roles* (Kozaki, Kitamura y Mizoguchi) | Capítulo Springer, LNCS 7603, 2012, pp. 227–236; ficha [Springer](https://link.springer.com/chapter/10.1007/978-3-642-33876-2_21). Texto completo consultado en copia pública atribuida al autor en [ResearchGate](https://www.researchgate.net/publication/262175643_A_Model_of_Derived_Roles). No se afirma identidad binaria con la edición editorial; la copia indica © Springer-Verlag Berlin Heidelberg 2011. | §§2–3.1 y fig. 1 distinguen portador y rol, jugador potencial y dependencia contextual. §3.1 contrasta roles dependientes de continuantes y de ocurrencias/eventos. §4.4 y fig. 4 representan relaciones temporales con eventos pasados/futuros. La ref. [4] cita a Loebe 2007. | **Continuar evaluación dirigida de texto** por contexto, evento y tiempo. Es un modelo formal; no acredita asignación organizacional real, autoridad jurídica ni ejecución de un acto. |
| **W2019546779** · 10.1109/EDOCW.2010.23 · *Towards a Definition of Role-Related Concepts for Business Modeling* (Meertens, Iacob y Nieuwenhuis) | Texto completo legible en copia pública de [CiteSeerX](https://citeseerx.ist.psu.edu/document?doi=7c5f5e51b8e857322afc399969ced1012b6e2380&repid=rep1&type=pdf#page=1), cuyo encabezado identifica título, autores y afiliación University of Twente. La ficha [IEEE Xplore](https://ieeexplore.ieee.org/document/5629005/) identifica el registro del DOI; no se pudo cotejar allí el texto ni establecer que la copia consultada sea idéntica a la versión publicada. Licencia de redistribución no verificada; no se archiva la copia. | §II.A define el núcleo RMM de jugador, rol y contexto, y distingue clase potencial de jugador que efectivamente desempeña el rol. §II ilustra una unidad de negocio como jugador y “orderer” en actividad transaccional. §III.C trata servicios, derechos y responsabilidades. El propio texto deja restricciones de tiempo/lugar fuera del alcance. El cuerpo y la bibliografía citan a Loebe. | **Continuar evaluación dirigida de texto** por potencialidad, contexto y roles en modelado de negocio. Los ejemplos son conceptuales, no transacciones observadas; derechos/responsabilidades del modelo no prueban mandato legal. La dimensión temporal queda limitada. |
| **W4206325157** · 10.3233/FAIA210371 · *Towards a Unified Dispositional Framework for Realizable Entities* (Toyoshima, Barton, Jansen y Ethier) | Artículo de actas FOIS 2021, pp. 63–80; publicación editorial en línea 2022. Texto completo editorial [PDF](https://journals.sagepub.com/doi/pdf/10.3233/FAIA210371) y [ficha](https://journals.sagepub.com/doi/abs/10.3233/FAIA210371); la ficha declara CC BY-NC 4.0. | Impresas pp. 64–65 relacionan realizables/roles con procesos de tipo correlacionado y circunstancias físicas, sociales o institucionales. Impresas pp. 74–76 discuten la complejidad contextual de los roles sociales y los límites del análisis; los ejemplos son conceptuales. La ref. [46] y su llamada identifican Loebe. | **Continuar evaluación dirigida de texto** por la distinción entre disposición/rol realizable, contexto y proceso de realización. Rol no equivale a acto observado; el análisis social/normativo está fuera de alcance y no acredita una asignación empresarial ni autoridad. La licencia no convierte este cotejo en decisión de inclusión. |

## Mapa

```mermaid
flowchart LR
  S["R1: Loebe W2121939662"] --> K["Kozaki: rol dependiente de contexto, evento y tiempo"]
  S --> M["Meertens: potencialidad, rol y contexto de negocio"]
  S --> T["Toyoshima: realizable y proceso de realización"]
  T -. "misma obra, otro par" .-> R2["R2 / SRC-0003: conservar procedencia"]
  K --> D["Evaluación dirigida de texto"]
  M --> D
  T --> D
  D --> P["P histórico sin cambio; sin inclusión consolidada"]
```

## Límites y paso siguiente

- La evidencia son pasajes de los textos consultados; no sustituye una evaluación de calidad separada ni convierte modelos o ejemplos en observación empírica.
- Para Meertens queda pendiente fijar si la copia leída corresponde a la versión final publicada y verificar licencia antes de conservar o redistribuir material.
- Las tres obras mantienen P en etapa 1. El paso posterior es registrar el fundamento de etapa 2 en el instrumento conforme al protocolo; esta nota no cambia el instrumento maestro ni decisiones históricas.
- No se incorporan PDFs, imágenes ni texto sustancial. Acceso público no implica permiso de redistribución.
