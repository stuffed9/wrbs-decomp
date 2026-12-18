# GitHub Actions

[.github/workflows/build.yml](/.github/workflows/build.yml) builds `GWRE01`, `GWRJ01`, `WR0925KUS` and `GWRP01` on every push and pull request.
It uploads the objdiff progress report as the artifact `<version>_report` (for example `GWRE01_report`), which [ByteMatch](https://bytematch.dev) reads.
It runs in a private build container, `ghcr.io/stuffed9/wrbs-decomp-build:main`.

- [GitHub Actions](#github-actions)
  - [Build repository](#build-repository)
  - [Workflow](#workflow)
  - [ByteMatch](#bytematch)

## Build repository

The container is built by the **private** repository `stuffed9/wrbs-decomp-build`, made from the template [`encounter/dtk-template-build`](https://github.com/encounter/dtk-template-build).

> [!CAUTION]
> That repository must stay **private**, so that the game's files aren't exposed.

It holds only `orig/<version>/sys/main.dol` for the four versions: the build reads nothing else from the disc.
Its Dockerfile also downloads binutils and the compilers, which the workflow passes to `configure.py` with `--binutils` and `--compilers`.
Every push to it rebuilds the image through its own Actions workflow.

The image must give this repository read access.
In the package settings of `wrbs-decomp-build` on GitHub, under "Manage Actions access", add `wrbs-decomp` with the "Read" role:

![GitHub repository packages](images/github_build_repo_packages.png)
![GitHub package settings](images/github_package_settings.png)
![GitHub package Actions access](images/github_package_settings_access.png)

## Workflow

The workflow copies `/orig` from the container into the checkout and runs `configure.py --map` and `ninja all_source progress build/<version>/report.json` for each version, in separate jobs.
The `progress` target depends on the SHA-1 check, so the job fails, and uploads no report, while the linked `main.dol` doesn't match.

## ByteMatch

ByteMatch is an alternative to decomp.dev, which stopped accepting new projects.
