# Glossary

Terms as the prose uses them, drawn from a full read of the docs. The project already ships a 500-entry reference glossary (`docs/glossary.md`, `ABI`…`z/VM`); this table is a curated subset of domain terms with their usage drift, not a replacement. Alphabetical.

| Term | Definition | Aliases | Notes |
|------|------------|---------|-------|
| AllowedIPs | WireGuard setting that routes traffic to a peer and filters traffic accepted from it. | — | Also described as a receive-side ACL. |
| AppArmor | Ubuntu's per-application mandatory access control system. | — | Referenced as `apparmor` from pages where no such label exists (`software/`, `accessibility/`). |
| APT | Ubuntu's package management system; `apt` is its interactive CLI, `apt-get` the scripting one. | Advanced Packaging Tool | — |
| AT-SPI | Framework through which assistive technologies talk to applications over D-Bus. | — | Documented in `accessibility/dbus/`. |
| Autoinstall | Subiquity's unattended server installation mechanism. | automatic installation, automated installation | Inconsistent naming; `installation/autoinstallation/index.md` is a placeholder. |
| Bacula | Network backup suite with Director, File daemon and Catalog components. | — | — |
| BIND9 | The DNS server (and validating resolver) Ubuntu documents. | BIND | Both forms used. |
| BitLocker | Windows disk encryption that can block Ubuntu installation in dual-boot setups. | — | — |
| BRLTTY | Service that drives Braille displays. | BrlTTY | Capitalization varies. |
| CA | Certificate Authority issuing and signing certificates. | Certification Authority | Inconsistent in `security/certificates/`. |
| cloud-init | Tool that configures cloud instances at first boot. | — | — |
| CAKE | Queueing discipline used with `tc` for traffic shaping. | — | — |
| Chisel | Tool that extracts package slices to build minimal images. | — | — |
| chrony | NTP implementation; `chronyd` is the daemon and `chronyc` the client. | — | — |
| Clevis | Framework that automates LUKS unlocking, e.g. with a TPM. | — | — |
| COS | Canonical Observability Stack, the recommended successor to the LMA stack. | — | — |
| conffile | Package file marked by the maintainer as configuration, handled specially on upgrade. | — | — |
| CUPS | Common UNIX Printing System, used for print servers. | — | — |
| D-Bus | Inter-process messaging system underlying AT-SPI and systemd. | DBus | Both spellings in `accessibility/`. |
| DKMS | Dynamic Kernel Module Support; rebuilds out-of-tree modules such as NVIDIA's. | — | — |
| DHCP | Protocol that assigns network configuration automatically. | — | Servers: ISC Kea (current), isc-dhcp-server (deprecated). |
| Diátaxis | Framework splitting docs into tutorials, how-to guides, reference and explanation. | — | `docs/index.md` claims it but organizes by subject. |
| DNSSEC | DNS extension that authenticates record data using signatures. | — | Uses RRSIG, DNSKEY and DS records. |
| DPDK | User-space packet-processing toolkit, used with Open vSwitch. | — | — |
| DRBD | Replicated block device used for HA storage. | — | — |
| eBPF | Kernel facility for running sandboxed tracing and filtering programs. | BPF | Used interchangeably. |
| ESM | Expanded Security Maintenance, part of Ubuntu Pro. | — | — |
| FDE | Full-disk encryption. | hardware-backed disk encryption, TPM/FDE | Three names for the TPM-backed feature in `installation/disk-encryption/`. |
| Fence agent | Pacemaker component that isolates a failed node. | STONITH | — |
| FQDN | Fully qualified domain name. | — | — |
| GRUB | Bootloader used by Ubuntu. | GRUB2 | Both forms used. |
| HWE | Hardware Enablement kernel/stack delivering newer kernels on LTS. | — | Also a virtualization stack page (`virtualization/vm-tooling/virt-hwe.md`). |
| idmap | Samba mapping of Windows SIDs to Unix UIDs/GIDs, via backends such as `rid` and `autorid`. | IDMap | Capitalization varies. |
| iSCSI | Protocol carrying SCSI block storage over IP; clients are initiators, servers expose targets and LUNs. | ISCSI | — |
| journald | systemd's structured logging service. | — | Contrasted with rsyslog. |
| KDC | Kerberos Key Distribution Center. | — | — |
| Kea | ISC's current DHCP server. | ISC Kea, isc-kea | Package naming varies. |
| keytab | File holding Kerberos service keys. | — | — |
| Kerberos | Ticket-based network authentication protocol using realms and principals. | — | — |
| LDAP | Protocol for hierarchical directory access; OpenLDAP is Ubuntu's implementation. | — | — |
| LDIF | Text format for LDAP data and changes. | — | — |
| Livepatch | Service that patches a running kernel without reboot. | — | — |
| LMA | Logging, Monitoring and Alerting stack. | — | Dated demo in `performance/observability/set-up-your-lma-stack.md`. |
| LTS | Long-term support Ubuntu release. | — | Contrasted with interim releases. |
| LUKS | Linux disk-encryption format. | — | — |
| LVM | Logical Volume Management: physical volumes → volume groups → logical volumes. | — | — |
| LXD | Manager for system containers and VMs. | — | Distinct from LXC. |
| MTA / MDA / MUA | Mail transfer, delivery and user agents. | — | `servers/mail-services/`. |
| Multipass | Ubuntu tool for quickly launching VMs. | — | Reused via `reuse/common-multipass.txt`. |
| multipath | Aggregating redundant I/O paths to storage with device-mapper. | — | `blocklist` replaces older `blacklist`. |
| Netplan | YAML-based network configuration layer rendering to systemd-networkd or NetworkManager. | — | — |
| NetworkManager | Netplan backend used mostly on Desktop. | — | — |
| nginx | Web server. | Nginx | Capitalization varies. |
| NSS | Network Security Services crypto libraries (also Name Service Switch in SSSD pages). | — | Same acronym, two meanings. |
| NTP / NTS | Network Time Protocol / Network Time Security. | — | — |
| Open vSwitch | Virtual switch, optionally accelerated by DPDK. | OVS, OvS-DPDK | Capitalization varies. |
| Orca | Ubuntu's screen reader. | — | Has structural navigation, flat review and Orca modifier key concepts. |
| PAM | Pluggable Authentication Modules. | — | — |
| Pacemaker | Cluster resource manager, paired with Corosync; managed with `pcs` or `crmsh`. | — | `pcs` support wording conflicts across HA pages. |
| phased update | Staged rollout of `apt` updates to a fraction of machines. | — | — |
| PKCS#11 | Interface for cryptographic tokens; used with OpenSC and p11-kit. | — | — |
| PPA | Personal Package Archive. | — | — |
| principal | Kerberos identity for a user, host or service. | — | — |
| realm | Kerberos administrative domain. | — | — |
| Remmina | Remote desktop client. | — | — |
| RDP | Remote Desktop Protocol, used for desktop sharing. | — | — |
| Rock | Minimal Ubuntu OCI image built with Rockcraft. | ROCK | Spelled "ROCK" in `qemu-microvm.md`. |
| rsyslog | Traditional file-oriented logging daemon. | — | — |
| Samba | Windows interoperability suite for file, print and AD services. | — | — |
| SASL | Simple Authentication and Security Layer. | — | `saslauthd` provides password passthrough. |
| SEV-SNP | AMD encrypted VM technology with integrity protection. | — | — |
| SID | Windows Security Identifier; RID is its relative component. | — | — |
| smart card | Hardware token for login, via PIV/CAC and PKCS#11. | smartcard | Both spellings. |
| snap | Confined, self-contained package format. | snap package | Compared with deb in `software/packages/snap-and-deb-packages.md`. |
| SSSD | System Security Services Daemon for AD, LDAP and Kerberos identities. | — | — |
| StartTLS | Mechanism upgrading an LDAP connection to TLS. | START_TLS | Both forms used. |
| sudo-rs | Rust implementation of sudo. | — | — |
| systemd | Init system and service manager; manages units via `systemctl`. | Systemd | Glossary entry capitalized; prose is lowercase. |
| tags | Per-page MyST `{tags}` labels used for topic and Diátaxis indexing. | — | `topics.md` is not in the active toctree. |
| TDX | Intel Trust Domain Extensions for confidential VMs. | — | — |
| timesyncd | systemd's lightweight SNTP client. | systemd-timesyncd | — |
| TPM | Trusted Platform Module protecting disk-encryption keys. | — | — |
| TuneD | Profile-based system tuning service. | — | — |
| UEFI | Modern firmware interface replacing BIOS. | — | — |
| ufw | Uncomplicated Firewall, Ubuntu's iptables front end. | — | — |
| Ubuntu Desktop | GNOME-based edition of Ubuntu. | Desktop | — |
| Ubuntu Pro | Canonical subscription extending security coverage, including ESM and Livepatch. | Pro | — |
| Ubuntu Server | Server edition of Ubuntu. | — | Legacy metadata still says "Ubuntu Server documentation". |
| Ubuntu OS | Name for this combined Desktop and Server documentation set. | Ubuntu Operating System | — |
| uvtool | Utility for cloud-image VMs under libvirt. | UVtool | — |
| VFIO | Linux framework for device passthrough, used for GPU virtualization. | — | — |
| virtual machine | Emulated computer, managed by QEMU/KVM, libvirt, LXD or Multipass. | VM, VMS | Mixed forms. |
| WireGuard | Modern UDP VPN. | — | `PresharedKey`/`PreSharedKey` drift. |
| Winbind | Samba service mapping AD identities to local ones. | — | — |
| YubiKey | FIDO/U2F hardware key. | Yubikey | `docs/glossary.md` spells it "Yubikey". |

Note: the term list was extracted from a full read of the prose but is a curated subset; use `docs/glossary.md` for acronym coverage.
