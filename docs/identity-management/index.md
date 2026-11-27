```{tags}
Index,
Authentication
```

(identity-management)=
# Enterprise identity management on Ubuntu

Enterprise environments often centralize user accounts and authentication. This section details the main directory and authentication services in Ubuntu.

## OpenLDAP

OpenLDAP is an open-source directory service for storing and managing user, group, and resource information.

:::{toctree}
:hidden:
:titlesonly:

openldap/index
kerberos/index
sssd/index
:::

* {ref}`how-to-openldap`


## Kerberos

Kerberos is a network authentication protocol that uses tickets to authenticate users and services securely across a network.

* {ref}`how-to-kerberos`


## Network user authentication

SSSD connects remote identity providers such as Active Directory, LDAP and Kerberos.

* {ref}`network-user-authentication-with-sssd`
