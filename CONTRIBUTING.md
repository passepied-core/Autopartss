# Contribuir a AutoParts

## Estrategia de ramas

| Rama | Propósito | Se crea desde | Se integra en |
|---|---|---|---|
| `main` | Código en producción; cada merge es una versión etiquetada | — | — |
| `develop` | Integración continua del trabajo del equipo | `main` | `release/*` |
| `feature/*` | Una funcionalidad nueva | `develop` | `develop` (PR) |
| `release/*` | Preparación y estabilización de una versión | `develop` | `main` y `develop` (PR) |
| `hotfix/*` | Corrección urgente en producción | `main` | `main` y `develop` (PR) |

Todo cambio entra mediante Pull Request con al menos una aprobación y los checks del pipeline en verde.

## Versionado

Se usa Semantic Versioning (MAJOR.MINOR.PATCH). Cada release se etiqueta en `main` como `vX.Y.Z`; el pipeline publica en Docker Hub la imagen con esa versión y despliega al entorno `production`, que requiere aprobación manual.

## Commits

Mensajes descriptivos: qué se hizo, por qué y cómo se configuró. Prefijos recomendados: `feat:`, `fix:`, `ci:`, `docs:`, `chore:`.

## Seguridad

No subas secretos al repositorio. Usa GitHub Secrets y un `.env.example` sin valores.
