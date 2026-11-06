---
myst:
  html_meta:
    description: Deploy and manage containers on Ubuntu using LXD, Docker, and ROCK images with these practical guides.
---

```{tags}
Index,
Virtualization
```

(how-to-containers)=
# Containers

Containers are a lightweight, portable virtualization technology. They package software together with its dependencies so that applications can run consistently even across different environments.

## Overview

A high-level view of the container tools available in the Ubuntu ecosystem.

## LXD containers

LXD provides system containers that behave like lightweight virtual machines.

:::{toctree}
:titlesonly:

LXD <../virtual-machines/lxd>
:::

## Docker containers

Run and manage application containers with Docker, including storage, networking and logging.

:::{toctree}
:titlesonly:

docker-for-system-admins
:::

## Rocks

Rocks are Ubuntu-based OCI container images. Learn what they are and how to run them.

:::{toctree}
:titlesonly:

run-rocks-on-your-server
:::
