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

```{toctree}
:titlesonly:
:hidden:

intro-to-networking
networking-key-concepts
```


## Configuration

Network configuration in Ubuntu is done using Netplan. Find out more {ref}`About Netplan <about-netplan>` or get started with our {ref}`network configuration <configuring-networks>` walk-through, which gives a practical demonstration.

```{toctree}
:titlesonly:
:hidden:

about-netplan
configuring-networks
```


## Network shares

Sharing files and resources across a network is a common requirement.

```{toctree}
:maxdepth: 1

sharing/index
```

If you need to share network resources between Linux and Windows systems, see our sections on {ref}`Samba <intro-to-samba>` and {ref}`Active Directory <active-directory-integration>`.


## Time

```{toctree}
:maxdepth: 1

time/index
```


## DHCP

```{toctree}
:maxdepth: 1

dhcp/index
```


## Network tools

```{toctree}
:maxdepth: 1

network-tools/index
```
