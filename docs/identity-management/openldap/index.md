---
myst:
  html_meta:
    description: Install and configure OpenLDAP on Ubuntu Server with guides for access control, replication, TLS, user management, and backup.
---

```{tags}
Index,
Authentication
```

(how-to-openldap)=
# OpenLDAP

The Lightweight Directory Access Protocol, or LDAP, is a protocol for managing hierarchical data and accessing directories. The open source implementation used in Ubuntu is OpenLDAP.

These guides are intended to be sequential, so following them in the order presented below is suggested.

:::{toctree}
:titlesonly:

Introduction to OpenLDAP </explanation/identity/intro-to-openldap>
Install OpenLDAP </how-to/identity-management/install-openldap>
Set up access control </how-to/identity-management/access-control>
OpenLDAP with replication </how-to/identity-management/replication>
User and group management </how-to/identity-management/users-and-groups>
OpenLDAP and TLS </how-to/identity-management/ldap-and-tls>
Backup and restore </how-to/identity-management/backup-and-restore>
Introduction to passthrough authentication </how-to/identity-management/ldap-saslauthd-authentication-intro>
Passthrough authentication with Kerberos </how-to/identity-management/ldap-saslauthd-kerberos>
Set up an LDAP client </how-to/identity-management/ldap-client>
:::

