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
:hidden:
:titlesonly:
:caption: How-to

LXD <../virtual-machines/lxd>
docker-for-system-admins
run-rocks-on-your-server
:::

:::{toctree}
:hidden:
:titlesonly:
:caption: Explanation

container-tools-in-the-ubuntu-space
docker-storage-networking-and-logging
about-rock-images
:::

* {ref}`container-tools-in-the-ubuntu-space`


## LXD containers

LXD provides system containers that behave like lightweight virtual machines.

* {ref}`LXD <lxd>`


## Docker containers

Run and manage application containers with Docker, including storage, networking and logging.

* {ref}`docker-for-system-admins`
* {ref}`docker-storage-networking-and-logging`


## Rocks

Rocks are Ubuntu-based OCI container images. Learn what they are and how to run them.

* {ref}`about-rock-images`
* {ref}`run-rocks-on-your-server`
