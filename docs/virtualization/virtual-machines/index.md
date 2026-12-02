---
myst:
  html_meta:
    description: Create and manage virtual machines on Ubuntu using Multipass, UVtool, QEMU, libvirt, and virt-manager with these comprehensive guides.
---

```{tags}
Index,
Virtualization
```

# Virtual machines

Virtual machines (VMs) emulate complete computers, letting you run other operating systems on your Ubuntu host. These guides cover the available tools and how to use them.

## Overview

A look at the VM tools available in the Ubuntu ecosystem.

:::{toctree}
:hidden:
:titlesonly:
:caption: How-to

multipass
cloud-image-vms-with-uvtool
lxd
qemu
enable-nested-virtualization
vGPU with QEMU/KVM <gpu-virtualization-with-qemu-kvm>
:::

:::{toctree}
:hidden:
:titlesonly:
:caption: Explanation

vm-tools-in-the-ubuntu-space
qemu-microvm
qemu-machine-types
live-migration
:::

* {ref}`vm-tools-in-the-ubuntu-space`


### VMs in Ubuntu

Create and run VMs using Multipass, UVtool, LXD and QEMU.

* {ref}`multipass`
* {ref}`cloud-image-vms-with-uvtool`
* {ref}`lxd`
* {ref}`qemu`


## Using VMS

Common tasks when working with VMs, including nested virtualization, microVMs, machine types and live migration.

* {ref}`enable-nested-virtualization`
* {ref}`qemu-microvm`
* {ref}`qemu-machine-types`
* {ref}`live-migration`
