## CI/CD in this project (GitLab)

This project uses GitLab CI/CD to build, test, and publish container images for the backend and frontend.
The pipeline definition lives in [.gitlab-ci.yml](../../.gitlab-ci.yml).

## Overview

The pipeline consists of three stages:

- **build**: Build Python packages for backend and frontend.
- **test**: Run backend test suite.
- **release**: Build OCI container images using the repository Dockerfiles and push them to the GitLab Container Registry.

In addition, a GitLab SAST template is included to perform static application security testing.

## Tooling

### uv (Python packaging)

The build and test jobs use the official `uv` container image (`ghcr.io/astral-sh/uv`). `uv` is responsible for:

- Resolving and downloading dependencies.
- Building distributable artifacts (`uv build`).
- Running tests (`uv run pytest`).

The pipeline pins the `uv` and Python versions via CI variables (`UV_VERSION`, `PYTHON_VERSION`, `BASE_LAYER`).

### buildah (container builds)

Release jobs use `quay.io/buildah/stable` to build and push images without relying on a Docker daemon.
The configuration sets:

- `STORAGE_DRIVER=vfs`
- `BUILDAH_FORMAT=docker`

This is a common setup for running Buildah in CI environments.

## Jobs and behavior

### Build jobs

- **build-backend**: Installs backend dependencies and builds the backend package.
- **build-frontend**: Installs frontend dependencies and builds the frontend package.

Both jobs run in the **build** stage.

### Test job

- **test**: Installs dependencies for all packages and runs `pytest` for the backend.

This job runs in the **test** stage.

### Release jobs (container registry)

Release jobs build container images from the Dockerfiles in `backend/Dockerfile` and `frontend/Dockerfile` and push them to the GitLab Container Registry.

There are two release modes:

1. **Tagged images (only on Git tags)**
	- **release-tagged** pushes `.../split_happens:$CI_COMMIT_TAG`
	- **release-frontend-tagged** pushes `.../split_happens_frontend:$CI_COMMIT_TAG`

	These jobs are guarded by `rules: if: $CI_COMMIT_TAG`. They will be **skipped** for branch pipelines (push/MR) because `$CI_COMMIT_TAG` is empty unless the pipeline was triggered by a Git tag.

2. **Latest images (runs for normal pipelines)**
	- **release-latest** pushes `.../split_happens:latest`
	- **release-frontend-latest** pushes `.../split_happens_frontend:latest`

	These jobs do not define `rules`, so they run whenever the pipeline reaches the **release** stage (unless your GitLab project settings restrict the pipeline or required credentials are missing).

## How to trigger a tagged release

To publish versioned images, create and push a Git tag:

```bash
git tag v0.2.0
git push origin v0.2.0
```

This creates a tag pipeline where `$CI_COMMIT_TAG` is set, enabling the `*-tagged` release jobs.

## Required GitLab variables / permissions

The release jobs authenticate against the GitLab Container Registry using predefined CI variables:

- `CI_REGISTRY`
- `CI_REGISTRY_USER`
- `CI_REGISTRY_PASSWORD`

The pipeline expects these to be available at runtime. If you are using protected branches/tags, ensure the jobs run in a context where the registry credentials are accessible.

## Platform note (frontend)

The frontend is built with Flet. Flet applications are not cross-compiled in this setup, therefore the produced frontend container image is intended to run on Linux.

## Security scanning (SAST)

The pipeline includes GitLab’s SAST template (`Jobs/SAST.gitlab-ci.yml`). This adds security scanning jobs to the pipeline according to GitLab defaults and project settings.

