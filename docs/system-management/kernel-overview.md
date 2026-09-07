---
myst:
  html_meta:
    description: "Explanation of the Linux kernel, which manages an Ubuntu system's resources."
---

```{tags}
Explanation,
System management
```

(kernel-overview)=
# Kernel overview

At the core of the Ubuntu operating system is the Linux kernel, which manages and controls the hardware resources for your device or computer. It is one of the first software programs a booting device loads and runs on the central processing unit (CPU). The Linux kernel manages the system's hardware environment so other programs like the operating system's user space programs and application software programs can run well without modification on a variety of different platforms and without needing to know very much about that underlying system.

![kernel](../images/kernel.png)


## What the kernel does

The Linux kernel controls the I/O (networking, storage, graphics, interface devices), CPU, memory, inter-process communication, device drivers, filesystem management, and system calls. If a program needs information from memory or another process, the kernel can quickly get it since it manages the hardware and multi-tasking. The kernel also makes it easier for processes to communicate with each other.

## Kernel architecture

The Linux kernel is monolithic. A monolithic kernel is an OS architecture where all device drivers, file system(s), and application inter-process communication mechanisms work in kernel space. This means that the kernel alone defines the high level virtual interface over computer hardware. A set of primitives or system calls implement all Operating System (OS) services such as process management, concurrency, and memory management. Device drivers can be added to the kernel as modules.

Linux supports true preemptive multitasking, virtual memory, shared libraries, demand loading, shared copy-on-write executables, memory management, the Internet protocol suite, and threading.

### Kernel mode and user mode

Within the operating system, the kernel runs in kernel mode and user processes run in user mode. Code running in kernel mode has unrestricted access to the processor and main memory. Most of the software you interact with runs in user space, and interfaces with the kernel to accomplish tasks.

## Kernel modules

The complete functionality of any given kernel is determined by the included modules and the kernel configuration for both hardware and the expected workloads that are run on it.

Kernel modules are binary programs that extend a kernel's ability to control the computing system's hardware or add additional system capabilities like high-performance networking or non-standard graphics, etc.

- The General Availability (`GA`) kernel is shipped by default with an Ubuntu Long Term Support (LTS) release, and the GA kernel track stays on the same kernel version for its life, receiving security and bug fixes. This is the default kernel in Ubuntu Server.

- The Hardware Enablement (`HWE`) kernel is a newer kernel that has been backported to an earlier release to support newer hardware. This kernel changes with each point release. It is the default on Ubuntu Desktop (after the first point release), and optional on Ubuntu Server.


## Development

The kernel is written primarily in C, alongside assembly language and, since kernel version 6.1, Rust. The kernel is developed by contributors worldwide; development discussions can be viewed on the Linux Kernel Mailing List (LKML).

## Further reading

You can find more information at: https://kernel.org/
