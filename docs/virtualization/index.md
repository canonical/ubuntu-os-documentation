```{tags}
Index,
Virtualization
```

(virtualization)=
# Virtualization and containers on Ubuntu

Virtualization lets you run multiple isolated systems on a single machine. This section covers virtual machines, containers and the tooling to manage them.

:::{toctree}
:hidden:
:titlesonly:
:caption: How-to

vGPU with QEMU/KVM <gpu-virtualization-with-qemu-kvm>
:::

:::{toctree}
:hidden:
:titlesonly:
:caption: Explanation

intro-to-virtualization
:::

:::{toctree}
:hidden:
:titlesonly:
:caption: More

virtual-machines/index
containers/index
vm-tooling/index
:::

## Introduction

* {ref}`intro-to-virtualization`



## Virtual machines

Create and run full virtual machines using tools such as Multipass, QEMU and libvirt.

* {doc}`virtual-machines/index`



## Containers

Run lightweight, portable containers with technologies such as LXD and Docker.

* {ref}`how-to-containers`



## VM tooling

Tools for managing virtual machines, including libvirt, virt-manager and confidential computing options.

* {doc}`vm-tooling/index`


## Virtual GPU

A virtual GPU (vGPU) partitions a physical GPU to enable GPU-accelerated workloads in virtualized environments.

* {ref}`vGPU with QEMU/KVM <gpu-virtualization-with-qemu-kvm>`
