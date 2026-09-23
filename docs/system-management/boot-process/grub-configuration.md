---
myst:
  html_meta:
    description: How to configure GRUB2 on Ubuntu, including setting a default kernel and installing HWE kernels to test alternate versions.
---

```{tags}
How-to,
System management
```

(grub-configuration)=
# GRUB2 configuration


The `GRUB2` bootloader can be configured by making changes to the `/etc/default/grub` file. If you would first like more information, see our explanations {ref}`about GRUB2 <about-grub2>` and the {ref}`boot process <boot-process-overview>`.

To first check what is in the `/etc/default/grub` file, run the following command:

```{terminal}
cat /etc/default/grub
```

You can also check all the menu entries that are available for boot:

```{terminal}
grep 'menuentry ' /etc/boot/grub.cfg
```

Any menu entry returned by this command is available to boot. Depending on the time, you may have more than one entry.

## Further reading

Much more detailed information about GRUB2 configuration can be viewed using the command-line GNU manual:

```{terminal}
info -f grub -n 'Simple configuration'
```

Which is also available online in the official [GNU project documentation](https://www.gnu.org/software/grub/manual/grub/html_node/Simple-configuration.html).


## Using HWE kernels to test alternate versions

Ubuntu LTS releases provide two supported kernel tracks:

* **General Availability (GA)** kernel: The default, stable kernel version that ships with the LTS release. This kernel receives security updates and bug fixes, but does not change major versions.
* **Hardware Enablement (HWE)** kernel: A newer kernel from a non-LTS release that has been backported to the current LTS. It provides improved hardware support and features, especially useful for newer devices.

In this section we install and boot into the HWE kernel to compare multiple supported kernel versions via the GRUB boot menu.

:::{note}
This is a supported and safe way to test newer kernel versions, without manually downloading `.deb` files or using unsupported kernels from the Ubuntu Mainline PPA repository. The Mainline PPA provides upstream Linux kernel builds maintained by Canonical for testing purposes. These kernels are **not officially supported**, receive no security updates, and are **not integrated with the Ubuntu kernel stack**. They are intended for developers, hardware debugging, and regression testing only.
:::


Check the currently running kernel version, which should show something like `7.0.0-XX-generic` (the default GA kernel on Ubuntu 26.04 LTS):

```{terminal}
uname -r
```

To install the latest HWE kernel available for Ubuntu 26.04 LTS, run the following:

```{terminal}
sudo apt update && sudo apt install --install-recommends linux-generic-hwe-26.04
```

The system now has two bootable kernel versions. To list the installed kernel packages, run:

```{terminal}
dpkg --list | grep linux-image

ii  linux-image-7.0.0-30-generic     7.0.0-30.30    amd64    Signed kernel image generic
ii  linux-image-generic-hwe-26.04    7.0.0-30.30    amd64    Generic Linux kernel image
```

You should see your installed kernel image(s) and the HWE metapackage (`linux-image-generic-hwe-26.04`).

:::{note}
Note that if you are running this soon after a new LTS has been released, the HWE kernel version may initially be the same as the GA kernel. The HWE stack only provides newer kernels once the first point release (e.g. 26.04.1) backports one from a later interim release.
:::

By default, the most recently installed kernel is selected for booting. During boot, press a key when prompted to display the GRUB menu. Select your desired kernel version from the list.

:::{note}
If you want to know more about the HWE release cycle and supported kernel versions check [Ubuntu Kernel Lifecycle](https://ubuntu.com/kernel/lifecycle)
:::
