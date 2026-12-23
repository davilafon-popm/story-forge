# story-forge y story-audit: por separado, y mejor juntos

[English](integration.md) · Nuevo en story-forge 0.4.0 / story-audit 0.1.0

> El ecosistema completo —story-forge, story-audit y story-verify, los escenarios que usan uno, dos o los tres, los almacenes compartidos y el resumen de aprendizaje— está en [reference/ecosystem.md](../plugins/story-forge/reference/ecosystem.md). Esta página cubre redactar y auditar juntos.

story-forge y story-audit viven en repositorios separados ([story-forge](https://github.com/davilafon-popm/story-forge), [story-audit](https://github.com/davilafon-popm/story-audit)). Puedes instalar uno, el otro o los dos; el marketplace de story-forge ofrece ambos, y story-audit tiene además el suyo (`/plugin marketplace add davilafon-popm/story-audit`).

| Quieres | Instala | Obtienes |
| --- | --- | --- |
| Redactar historias desde requerimientos y diseños | `story-forge` | Revisión de alcance, fuentes, imágenes del diseño, redacción, lint, publicación, retro de sprint |
| Auditar historias que ya tienes (escritas por cualquiera, con cualquier herramienta) | `story-audit` | Auditoría de historia, de funcionalidad entre sprints y de móvil contra web; puntajes, atribución de hallazgos de QA, informe |
| Ambas, con ciclo de aprendizaje | las dos | Las lecciones de la auditoría llegan a la siguiente historia que se redacta |

```
/plugin install story-forge --marketplace davilafon-popm/story-forge
/plugin install story-audit --marketplace davilafon-popm/story-forge
```

## Qué comparten

Tres cosas, todas opcionales y de tu equipo, no de un plugin:

1. **El perfil del equipo** (`story-forge.profile.yaml`). story-audit lee el mismo archivo. Las secciones que solo usa un plugin las ignora el otro.
2. **El catálogo de chequeos** (`reference/check-catalog.md`, idéntico en los dos repositorios): el lint de story-forge corre los chequeos de "borrador" y story-audit los corre todos, con los mismos identificadores.
3. **El registro de hallazgos**, uno por mercado (`markets[].findings`), con el formato de `reference/findings-format.md`. Los dos plugins llevan una copia idéntica de ese archivo y `tools/check_shared_contracts.py`, en cada repositorio, verifica que sigan iguales.

## Versiones de los contratos y compatibilidad

Cada contrato compartido lleva su versión en el título (`(v1)`) y el CI lo compara palabra por palabra con `tools/check_shared_contracts.py`. Un cambio incompatible sube la versión del contrato y se publica en la misma versión de todos los repositorios que lo llevan.

| Contrato | Versión | story-forge | story-audit | story-verify |
| --- | --- | --- | --- | --- |
| `reference/ecosystem.md` | v1 | 0.6.0+ | 0.3.0+ | 0.3.0+ |
| `reference/findings-format.md` | v1 | 0.4.0+ | 0.1.0+ | 0.3.0+ |
| `reference/check-catalog.md` | v1 | 0.5.0+ | 0.2.0+ | — |
| Registro de auditoría (`record_version`) | 1 | — | 0.2.0+ | solo el esquema, desde 0.4.0 |
| Registro de verificación (`record_version`) | 2 | — | lo lee desde 0.4.0 | 0.2.0+ (lee v1) |
| Línea del registro de QA | 1 | — | 0.2.0+ | lo lee desde 0.2.0 |
| Esquemas JSON (`reference/schemas/`) | 1 | — | 0.4.0+ | 0.4.0+ |
| `scripts/build_brief.py`, `scripts/schema_check.py` | — | — | 0.4.0+ | 0.4.0+ |
| `tools/check_shared_contracts.py`, `tools/release.py` | — | 0.7.0+ | 0.4.0+ | 0.4.0+ |

Probadas juntas: story-forge 0.7.1, story-audit 0.4.1, story-verify 0.4.0.

## El ciclo

1. story-audit (`sa-audit`) audita historias y revisiones de QA y agrega lecciones **candidatas** al registro. La retro (`sf-retro`) y el lint de story-forge también pueden agregarlas.
2. El Product Owner las aprueba o rechaza (`sa-findings`, o editando el registro).
3. Al redactar, el lector de fuentes de story-forge carga las lecciones **aprobadas** que aplican al mercado, canal y situación de la historia, más un resumen de las historias hermanas. El redactor las resuelve y las lista en una tabla "Hallazgos previos aplicados" (no se publica); el lint las verifica.
4. Una lección que se repite (`audit.promote_after`, 3 por defecto) se propone como regla de la base de conocimiento y como chequeo del lint, y sale del registro.

Sin registro, cada plugin funciona igual que antes.

## Con tu propio redactor

story-audit no necesita story-forge. Cualquier redactor (una persona, otro plugin, un prompt) cierra el ciclo si lee las lecciones aprobadas del registro antes de escribir. El formato es simple: una tabla en una página de la wiki o en un archivo markdown.

## Configuraciones de una empresa

Los datos de una empresa (sitios, claves de proyecto, ids de páginas, componentes, teléfonos) van en un perfil privado en tu carpeta de trabajo. Nunca se suben aquí; `.gitignore` excluye `*.profile.yaml`.
