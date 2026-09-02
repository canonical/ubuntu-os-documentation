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
sudo awk -F\' '$1=="menuentry " {print i++ " : " $2}' /boot/grub/grub.cfg

0 : Ubuntu
```

In this case there is only one menu entry, so only one kernel is available for booting. Depending on the time, you may have more than one entry.

## Save a kernel as the default

The currently booted kernel can be set as default. This is useful if you want to always boot a specific kernel version, even if there are newer versions available. For example, cloud servers typically hide the boot menu and force the system to always boot the newest kernel, so that the cloud server can automatically boot as fast as possible.

For cloud images, the file that overrides user settings to hide the boot menu on cloud instances needs to be removed:

```{terminal}
sudo rm /etc/default/grub.d/50-cloudimg-settings.cfg
```

Then the GRUB2 configuration file can be edited with the desired config:

```{terminal}
nano /etc/default/grub
```

As an example, we can include the following configuration options in the file:

```ini
GRUB_DEFAULT="saved"
GRUB_SAVEDEFAULT="true"
GRUB_TIMEOUT=10
GRUB_TIMEOUT_STYLE="menu"
```

Where:

* `GRUB_SAVEDEFAULT="true"` saves the kernel the user selects from the menu, to be used as the new default (until another is selected)
* `GRUB_DEFAULT="saved"` specifies GRUB2 should use a previously saved record to decide which kernel to boot (instead of using `0` for the first entry or always using the newest kernel)
* `GRUB_TIMEOUT_STYLE="menu"` forces GRUB2 to display the text-based menu (hidden by cloud images to speed up the boot process)
* `GRUB_TIMEOUT=10` sets the boot menu duration to 10 seconds

By making these changes, when the user next reboots the server, the boot menu appears for 10 seconds, providing an opportunity to make a kernel selection. This choice is then remembered as the new permanent default (until it's changed again).

However, these changes to the file have no effect until GRUB2 is updated:

```{terminal}
sudo update-grub
```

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

ii  linux-image-6.11.0-42-generic    6.11.0-42.42   amd64    Signed kernel image generic
ii  linux-image-7.0.0-30-generic     7.0.0-30.30    amd64    Signed kernel image generic
ii  linux-image-generic-hwe-26.04    7.0.0-30.30    amd64    Generic Linux kernel image
```

You should see two different kernel versions -- one GA and one HWE.

:::{note}
Note that if you are running this soon after a new LTS has been released, the HWE kernel version may initially be the same as the GA kernel. The HWE stack only provides newer kernels once the first point release (e.g. 26.04.1) backports one from a later interim release.
:::

To allow kernel selection, you must modify GRUB settings via:

```{terminal}
sudo nano /etc/default/grub
```

Ensure that the following options are set:
```ini
GRUB_DEFAULT="saved"
GRUB_SAVEDEFAULT="true"
GRUB_TIMEOUT=10
GRUB_TIMEOUT_STYLE="menu"
```

Then to apply your changes, update GRUB with the following command, and then reboot:

```{terminal}
sudo update-grub
```
```{terminal}
sudo reboot
```

During boot, press a key when prompted to display the GRUB menu. Select your desired kernel version from the list.
You can then confirm which kernel is now running:

```{terminal}
uname -r
```

:::{note}
If you want to know more about the HWE release cycle and supported kernel versions check [Ubuntu Kernel Lifecycle](https://ubuntu.com/kernel/lifecycle)
:::

## Further reading

Much more detailed information about GRUB2 configuration can be viewed using the command-line GNU manual:

```{terminal}
info -f grub -n 'Simple configuration'
```
