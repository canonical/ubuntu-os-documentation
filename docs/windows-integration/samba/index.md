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
:titlesonly:

/explanation/windows/intro-to-samba
:::

## With Active Directory

Set up Samba as an Active Directory domain controller, or join an existing AD domain.

:::{toctree}
:titlesonly:

Set up a Samba AD Domain Controller </how-to/windows-integration/provision-samba-ad-controller>
Join an Active Directory domain </how-to/windows-integration/member-server-in-an-ad-domain>
:::

## Set up sharing services

Samba can be configured as a file server or print server, to share files and printers with Windows clients.

:::{toctree}
:titlesonly:

Set up a file server </how-to/windows-integration/file-server>
Set up a print server </how-to/windows-integration/print-server>
:::

## Access controls

Control access to Samba shares, including share permissions, AppArmor profiles and mounting CIFS shares permanently.

:::{toctree}
:titlesonly:

Share access controls </how-to/windows-integration/share-access-controls>
Create AppArmor profile </how-to/windows-integration/apparmor-profile>
Mount CIFS shares permanently </how-to/windows-integration/mount-cifs-shares-permanently>
:::

## Legacy options

These options are now deprecated, but still available. 

:::{toctree}
:titlesonly:

NT4 domain controller </how-to/windows-integration/nt4-domain-controller-legacy>
OpenLDAP backend </how-to/windows-integration/openldap-backend-legacy>
:::

## See also

* Explanation: {ref}`introduction-to-samba`
