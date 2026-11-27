---
myst:
  html_meta:
    description: Configure Samba on Ubuntu Server as an Active Directory Domain Controller, file server, or print server with share access controls.
---

```{tags}
Index,
Windows
```

(how-to-samba)=
# Samba

A Samba server can be deployed as a full Active Directory Domain Controller (Samba AD/DC), providing authentication to domain users -- whether Linux or Windows. 

## Introduction to Samba

If you are new to Samba, start with our overview of what it is and what it can do.

:::{toctree}
:hidden:
:titlesonly:
:caption: How-to

Set up a Samba AD Domain Controller <provision-samba-ad-controller>
Join an Active Directory domain <member-server-in-an-ad-domain>
Set up a file server <file-server>
Set up a print server <print-server>
Share access controls <share-access-controls>
Create AppArmor profile <apparmor-profile>
Mount CIFS shares permanently <mount-cifs-shares-permanently>
NT4 domain controller <nt4-domain-controller-legacy>
OpenLDAP backend <openldap-backend-legacy>
:::

:::{toctree}
:hidden:
:titlesonly:
:caption: Explanation

intro-to-samba
:::

* {ref}`intro-to-samba`


## With Active Directory

Set up Samba as an Active Directory domain controller, or join an existing AD domain.

* {ref}`Set up a Samba AD Domain Controller <provision-samba-ad-controller>`
* {ref}`Join an Active Directory domain <member-server-in-an-ad-domain>`


## Set up sharing services

Samba can be configured as a file server or print server, to share files and printers with Windows clients.

* {ref}`Set up a file server <samba-file-server>`
* {ref}`Set up a print server <samba-print-server>`


## Access controls

Control access to Samba shares, including share permissions, AppArmor profiles and mounting CIFS shares permanently.

* {ref}`Share access controls <share-access-controls>`
* {ref}`Create AppArmor profile <samba-apparmor-profile>`
* {ref}`Mount CIFS shares permanently <mount-cifs-shares-permanently>`


## Legacy options

These options are now deprecated, but still available. 

* {ref}`NT4 domain controller <nt4-domain-controller-legacy>`
* {ref}`OpenLDAP backend <openldap-backend-legacy>`


## See also

* Explanation: {ref}`introduction-to-samba`
