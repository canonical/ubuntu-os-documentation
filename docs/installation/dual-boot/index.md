```{tags}
Index,
Installation,
Windows
```

(dual-boot)=
# Install Ubuntu in a dual-boot setup

You might need to perform some extra steps if you're installing Ubuntu alongside an existing Windows system.

## BitLocker

If your Windows device uses BitLocker drive encryption, you may need to turn it off or account for it before you install Ubuntu.

:::{toctree}
:hidden:
:titlesonly:
:caption: How-to

turn-off-bitlocker-in-windows
reconfigure-windows-to-use-ahci
:::

:::{toctree}
:hidden:
:titlesonly:
:caption: Reference

bitlocker-during-ubuntu-installation
intel-rst-during-ubuntu-installation
:::

* {ref}`bitlocker-during-ubuntu-installation`
* {ref}`turn-off-bitlocker-in-windows`


## Intel RST

Windows systems using Intel Rapid Storage Technology (RST) may need to be reconfigured so that Ubuntu can access the disk.

* {ref}`intel-rst-during-ubuntu-installation`
* {ref}`reconfigure-windows-to-use-ahci`
