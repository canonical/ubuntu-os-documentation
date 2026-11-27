---
myst:
  html_meta:
    description: Join Ubuntu Server to Microsoft Active Directory domains and forests using Winbind with rid or autorid backends.
---

```{tags}
Index,
Windows
```

(active-directory-integration)=
# Active Directory integration

If you have a Microsoft Active Directory domain set up, you can join your Ubuntu Server to it. There are a number of choices you need to make about your setup before you can begin, so you may want to refer to the Configuration section first.


## Introduction

New to Active Directory integration? Start with an overview of the concepts and terminology.

:::{toctree}
:hidden:
:titlesonly:
:caption: How-to

Prepare to join a domain <join-a-domain-with-winbind-preparation>
Join a simple domain with the rid backend <join-a-simple-domain-with-the-rid-backend>
Join a forest with the rid backend <join-a-forest-with-the-rid-backend>
Join a forest with the autorid backend <join-a-forest-with-the-autorid-backend>
:::

:::{toctree}
:hidden:
:titlesonly:
:caption: Explanation

intro-to-ad-integration
Choosing an integration method <choosing-an-integration-method>
Security identifiers (SIDs) <security-identifiers-sids>
Identity Mapping (idmap) backends <identity-mapping-idmap-backends>
The rid idmap backend <the-rid-idmap-backend>
The autorid idmap backend <the-autorid-idmap-backend>
:::

* {ref}`intro-to-ad-integration`


## Configuration

This section will talk you through the options available and help you make the appropriate choices for your setup.

* {ref}`Choosing an integration method <choosing-an-integration-method>`
* {ref}`Security identifiers (SIDs) <security-identifiers-sids>`
* {ref}`Identity Mapping (idmap) backends <identity-mapping-idmap-backends>`
* {ref}`The rid idmap backend <the-rid-idmap-backend>`
* {ref}`The autorid idmap backend <the-autorid-idmap-backend>`


## Integration

If you have a Microsoft Active Directory domain set up, you can join your Ubuntu Server to it. There are a number of choices you need to make about your setup before you can begin, so you may want to refer to our {ref}`AD integration explanations <explanation-active-directory-integration>` first.

* {ref}`Prepare to join a domain <join-a-domain-with-winbind-preparation>`
* {ref}`Join a simple domain with the rid backend <join-a-simple-domain-with-the-rid-backend>`
* {ref}`Join a forest with the rid backend <join-a-forest-with-the-rid-backend>`
* {ref}`Join a forest with the autorid backend <join-a-forest-with-the-autorid-backend>`
