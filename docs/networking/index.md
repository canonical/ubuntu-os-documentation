---
myst:
  html_meta:
    description: Ubuntu Server networking guides covering Netplan configuration, DNS/DNSSEC, FTP, DHCP, time synchronization, and network troubleshooting.
---

```{tags}
Index,
Networking
```

(networking)=
# Networking

If you are new to networking, start with our {ref}`intro-to-networking` and `networking-key-concepts` to understand the key terms and concepts.

:::{toctree}
:hidden:
:titlesonly:
:caption: Explanation

intro-to-networking
networking-key-concepts
about-netplan
configuring-networks
:::

:::{toctree}
:hidden:
:titlesonly:
:caption: More

sharing/index
time/index
dhcp/index
network-tools/index
:::



## Configuration

Network configuration in Ubuntu is done using Netplan. Find out more {ref}`About Netplan <about-netplan>` or get started with our {ref}`network configuration <configuring-networks>` walk-through, which gives a practical demonstration.



## Network shares

Sharing files and resources across a network is a common requirement.

* {ref}`network-sharing`


If you need to share network resources between Linux and Windows systems, see our sections on {ref}`Samba <intro-to-samba>` and {ref}`Active Directory <active-directory-integration>`.


## Time

Keep your system clock accurate by synchronizing it over the network.

* {ref}`time`



## DHCP

Automatically assign IP addresses to devices on your network with a DHCP server.

* {ref}`dhcp`



## Network tools

Additional networking services and utilities, including DNS name resolution, virtual switching and traffic management.

* {ref}`network-tools`
