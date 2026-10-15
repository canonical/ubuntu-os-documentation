# How-to guides

## Installation

### The basics

:::{toctree}
:titlesonly:

/installation/try-ubuntu-desktop
/installation/create-a-bootable-usb-stick
/installation/install-ubuntu-desktop
/installation/install-ubuntu-server
/installation/attach-your-ubuntu-pro-subscription
:::

### Disk encryption

:::{toctree}
:titlesonly:

/installation/disk-encryption/encrypt-your-disk-with-tpm
/installation/disk-encryption/configure-hardware-backed-disk-encryption
/installation/disk-encryption/recover-data-from-hardware-backed-disk-encryption
/installation/disk-encryption/tpm-backed-luks-decryption-with-clevis
:::

### Dual-booting with Windows

:::{toctree}
:titlesonly:

/installation/dual-boot/turn-off-bitlocker-in-windows
/installation/dual-boot/reconfigure-windows-to-use-ahci
:::

### Advanced installation

:::{toctree}
:titlesonly:

/installation/advanced-installation/how-to-netboot-the-server-installer-on-amd64
/installation/advanced-installation/netboot-the-server-installer-via-uefi-pxe-on-arm-aarch64-arm64-and-x86-64-amd64
/installation/advanced-installation/choosing-between-the-arm64-and-arm64-largemem-installer-options
/installation/advanced-installation/netboot-the-live-server-installer-on-ibm-power-ppc64el-with-petitboot
/installation/advanced-installation/how-to-start-a-live-server-installation-on-ibm-power-ppc64el-with-a-virtual-cd-rom-and-petitboot
/installation/advanced-installation/interactive-live-server-installation-on-ibm-z-vm-s390x
/installation/advanced-installation/non-interactive-ibm-z-vm-autoinstall-s390x
/installation/advanced-installation/interactive-live-server-installation-on-ibm-z-lpar-s390x
/installation/advanced-installation/non-interactive-ibm-z-lpar-autoinstall-s390x
:::

## Ubuntu Desktop basics

:::{toctree}
:titlesonly:

/graphical-interface/record-the-screen
/graphical-interface/share-your-desktop-remotely
/graphical-interface/access-a-remote-desktop
/graphical-interface/start-an-application-at-login
/graphical-interface/change-the-default-terminal
:::

## Accessibility

### Visual impairment

:::{toctree}
:titlesonly:

/accessibility/visual-impairments/read-screen-aloud
/accessibility/visual-impairments/read-screen-in-braille
/accessibility/visual-impairments/navigate-the-screen-using-the-screen-reader
/accessibility/visual-impairments/read-documents-and-web-pages-using-the-screen-reader
/accessibility/visual-impairments/add-dictionary-entries
/accessibility/visual-impairments/improve-screen-reader-usability
/accessibility/visual-impairments/adjust-the-contrast
/accessibility/visual-impairments/change-text-size-on-the-screen
/accessibility/visual-impairments/magnify-a-screen-area
/accessibility/visual-impairments/make-the-keyboard-cursor-blink
:::

### Hearing impairment

:::{toctree}
:titlesonly:

/accessibility/hearing-impairments/flash-the-screen-for-alert-sounds
:::

### Mobility impairment

:::{toctree}
:titlesonly:

/accessibility/mobility-impairments/adjust-the-speed-of-the-mouse-and-touchpad
/accessibility/mobility-impairments/click-and-move-the-mouse-pointer-using-the-keypad
/accessibility/mobility-impairments/adjust-the-double-click-speed
/accessibility/mobility-impairments/simulate-a-right-mouse-click
/accessibility/mobility-impairments/simulate-clicking-by-hovering
/accessibility/mobility-impairments/navigate-the-interface-using-the-keyboard
/accessibility/mobility-impairments/manage-repeated-key-presses
/accessibility/mobility-impairments/turn-on-bounce-keys
/accessibility/mobility-impairments/turn-on-slow-keys
/accessibility/mobility-impairments/turn-on-sticky-keys
/accessibility/mobility-impairments/use-an-on-screen-keyboard
:::

## Managing Ubuntu

### Packages

:::{toctree}
:titlesonly:

/software/packages/package-management
/software/configuration-and-sources/add-a-software-repository
/software/updates/automatic-updates
/software/updates/snapshot-service
/graphical-interface/gpu-drivers/install-nvidia-drivers
/software/packages/install-an-application
/software/packages/remove-an-application
:::

### Releases and support

:::{toctree}
:titlesonly:

/system-management/releases-and-support/upgrade-ubuntu-desktop
/system-management/releases-and-support/upgrade-ubuntu-server
/system-management/releases-and-support/switch-between-an-lts-and-interim-release
/system-management/system-utilities/install-languages
:::

### Backups and version control

:::{toctree}
:titlesonly:

/storage/backups/install-bacula
/storage/backups/install-rsnapshot
/storage/backups/back-up-using-shell-scripts
/storage/backups/install-etckeeper
/storage/backups/install-gitolite
:::

## Security

### Introduction

:::{toctree}
:titlesonly:

/security/user-management
/security/apparmor
/security/firewalls
/security/console-security
:::

### SSH

:::{toctree}
:titlesonly:

/security/ssh/openssh-server
/security/ssh/two-factor-authentication-with-totp-or-hotp
/security/ssh/two-factor-authentication-with-u2f-or-fido
:::

### Smart cards

:::{toctree}
:titlesonly:

/authentication/smart-cards/smart-card-authentication
/authentication/smart-cards/smart-card-authentication-with-ssh
/authentication/smart-cards/log-in-using-a-smart-card
/authentication/smart-cards/enable-smart-cards-in-snapped-browsers
:::

### VPNs

:::{toctree}
:titlesonly:

/security/vpns/install-openvpn
:::

### WireGuard VPN

:::{toctree}
:titlesonly:

/security/vpns/wireguard-vpn/peer-to-site
/security/vpns/wireguard-vpn/peer-to-site-on-router
/security/vpns/wireguard-vpn/on-an-internal-system
/security/vpns/wireguard-vpn/site-to-site
/security/vpns/wireguard-vpn/vpn-as-the-default-gateway
/security/vpns/wireguard-vpn/common-tasks
/security/vpns/wireguard-vpn/security-tips
/security/vpns/wireguard-vpn/troubleshooting
:::

### DNSSEC

:::{toctree}
:titlesonly:

/security/dnssec/install-dnssec
/security/dnssec/dnssec-troubleshooting
:::

### Certificates

:::{toctree}
:titlesonly:

/security/certificates/obtain-tls-certificates
/security/certificates/install-a-root-ca-certificate-in-the-trust-store
:::

## Performance

:::{toctree}
:titlesonly:

/performance/observability/set-up-your-lma-stack
/performance/observability/install-logwatch
/performance/observability/install-munin
/performance/observability/install-nagios
/performance/observability/use-nagios-with-munin
:::

## Networking

### Network tools

:::{toctree}
:titlesonly:

/networking/network-tools/install-dns
/networking/network-tools/dpdk-with-open-vswitch
/networking/network-tools/install-doca-ofed
/networking/network-tools/traffic-shaping-tc-cake
:::

### Sharing

:::{toctree}
:titlesonly:

/networking/sharing/ftp
/networking/sharing/cups-print-server
/networking/sharing/install-nfs
:::

### DHCP

:::{toctree}
:titlesonly:

/networking/dhcp/install-isc-kea
/networking/dhcp/install-isc-dhcp-server
:::

### Time

:::{toctree}
:titlesonly:

/networking/time/serve-ntp-with-chrony
/networking/time/chrony-client
/networking/time/timedatectl-and-timesyncd
:::

## Storage

### Volumes and block devices

:::{toctree}
:titlesonly:

/storage/manage-logical-volumes
/storage/iscsi-initiator-or-client
/high-availability/install-drbd
:::

### Databases

:::{toctree}
:titlesonly:

/storage/databases/install-mysql
/storage/databases/install-postgresql
:::

## Services

### Web services

:::{toctree}
:titlesonly:

/servers/web-services/install-a-squid-server
/servers/web-services/install-apache2
/servers/web-services/configure-apache2-settings
/servers/web-services/use-apache2-modules
/servers/web-services/install-nginx
/servers/web-services/configure-nginx
/servers/web-services/use-nginx-modules
/servers/web-services/install-php
/servers/web-services/install-ruby-on-rails
:::

### Mail services

:::{toctree}
:titlesonly:

/servers/mail-services/install-postfix
/servers/mail-services/install-exim4
/servers/mail-services/install-dovecot
:::

## Virtualization and containers in Ubuntu

### Virtual machines

:::{toctree}
:titlesonly:

/virtualization/virtual-machines/multipass
/virtualization/virtual-machines/cloud-image-vms-with-uvtool
/virtualization/virtual-machines/lxd
/virtualization/virtual-machines/qemu
/virtualization/virtual-machines/enable-nested-virtualization
:::

### Containers

:::{toctree}
:titlesonly:

/virtualization/containers/docker-for-system-admins
/virtualization/containers/run-rocks-on-your-server
:::

### VM tooling

:::{toctree}
:titlesonly:

/virtualization/vm-tooling/sev-snp
/virtualization/vm-tooling/intel-tdx
/virtualization/vm-tooling/virt-hwe
/virtualization/vm-tooling/libvirt
/virtualization/vm-tooling/virtual-machine-manager
/virtualization/gpu-virtualization-with-qemu-kvm
:::

## Windows integration

### Active Directory

:::{toctree}
:titlesonly:

/windows-integration/active-directory/join-a-domain-with-winbind-preparation
/windows-integration/active-directory/join-a-simple-domain-with-the-rid-backend
/windows-integration/active-directory/join-a-forest-with-the-rid-backend
/windows-integration/active-directory/join-a-forest-with-the-autorid-backend
:::

### Samba

:::{toctree}
:titlesonly:

/windows-integration/samba/provision-samba-ad-controller
/windows-integration/samba/member-server-in-an-ad-domain
/windows-integration/samba/file-server
/windows-integration/samba/print-server
/windows-integration/samba/share-access-controls
/windows-integration/samba/apparmor-profile
/windows-integration/samba/mount-cifs-shares-permanently
/windows-integration/samba/nt4-domain-controller-legacy
/windows-integration/samba/openldap-backend-legacy
:::

### Virtualization on Windows

:::{toctree}
:titlesonly:

/windows-integration/ubuntu-on-hyper-v
:::

## Identity management

### OpenLDAP

:::{toctree}
:titlesonly:

/identity-management/openldap/install-openldap
/identity-management/openldap/access-control
/identity-management/openldap/replication
/identity-management/openldap/users-and-groups
/identity-management/openldap/ldap-and-tls
/identity-management/openldap/backup-and-restore
/identity-management/openldap/ldap-saslauthd-authentication-intro
/identity-management/openldap/ldap-saslauthd-kerberos
/identity-management/openldap/ldap-client
:::

### Kerberos

:::{toctree}
:titlesonly:

/identity-management/kerberos/install-a-kerberos-server
/identity-management/kerberos/configure-service-principals
/identity-management/kerberos/kerberos-encryption-types
/identity-management/kerberos/set-up-secondary-kdc
/identity-management/kerberos/basic-workstation-authentication
/identity-management/kerberos/kerberos-with-openldap-backend
:::

### Network user authentication

:::{toctree}
:titlesonly:

/identity-management/sssd/with-active-directory
/identity-management/sssd/with-ldap
/identity-management/sssd/with-ldap-and-kerberos
/identity-management/sssd/troubleshooting
:::

## Troubleshooting and debugging

:::{toctree}
:titlesonly:

/graphical-interface/troubleshoot/bluetooth
/software/packages/report-a-bug
/performance/debugging/about-debuginfod
/performance/debugging/debug-symbol-packages
/performance/debugging/kernel-crash-dump
/performance/debugging/ebpf
:::
