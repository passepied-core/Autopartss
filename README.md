# AutoParts

Tienda de autopartes en Django con frontend separado, contenerizada con Docker.

## Pipeline CI/CD (GitHub Actions)

- Se dispara en push a `develop` y `main`, en tags `v*.*.*` y en pull requests a `main`.
- Lint, construcción de la imagen Docker, pruebas unitarias dentro del contenedor, análisis de vulnerabilidades con Docker Scout, pruebas de aceptación y publicación en Docker Hub si todo pasa.
- En pull requests: SonarQube con Quality Gate y revisión de dependencias. CodeQL analiza el código.
- Despliegue a producción simulado desde `main` o tags, con aprobación manual en el entorno `production`.

## Ramas y versionado

Ver [CONTRIBUTING.md](CONTRIBUTING.md).

## Secretos requeridos

`DOCKERHUB_USERNAME`, `DOCKERHUB_TOKEN`, `SONAR_TOKEN`, `ENV_FILE` (contenido completo del `.env`).

## Licencia

MIT, ver [LICENSE](LICENSE).

## Migraciones

Tras iniciar el contenedor, ejecutar python manage.py migrate para crear las tablas de la base de datos.
