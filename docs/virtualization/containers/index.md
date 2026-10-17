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

:::{toctree}
:titlesonly:

/explanation/virtualization/container-tools-in-the-ubuntu-space
:::

## LXD containers

LXD provides system containers that behave like lightweight virtual machines.

:::{toctree}
:titlesonly:

LXD </how-to/virtualization/lxd>
:::

## Docker containers

Run and manage application containers with Docker, including storage, networking and logging.

:::{toctree}
:titlesonly:

/how-to/virtualization/docker-for-system-admins
/explanation/virtualization/docker-storage-networking-and-logging
:::

## Rocks

Rocks are Ubuntu-based OCI container images. Learn what they are and how to run them.

:::{toctree}
:titlesonly:

/explanation/virtualization/about-rock-images
/how-to/virtualization/run-rocks-on-your-server
:::

