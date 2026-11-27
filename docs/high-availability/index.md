---
myst:
  html_meta:
    description: Understanding High Availability concepts including redundancy, failover, load balancing, and DRBD for minimal downtime in Ubuntu Server.
---

```{tags}
Index,
Server,
High Availability
```

(high-availability)=
# High Availability on Ubuntu

High Availability is a way to ensure minimal downtime if and when system failures occur by using redundancy, failover and load balancing to keep services running.

## Introduction

If you are new to High Availability, start with our introduction for an overview of the important terminology and concepts.

:::{toctree}
:hidden:
:titlesonly:
:caption: How-to

Install a Distributed Replicated Block Device (DRBD) <install-drbd>
:::

:::{toctree}
:hidden:
:titlesonly:
:caption: Reference

Migrate from crmsh to pcs <migrate-from-crmsh-to-pcs>
:::

:::{toctree}
:hidden:
:titlesonly:
:caption: Explanation

Introduction to High Availability <intro-to-high-availability>
Pacemaker resource agents <pacemaker-resource-agents>
Pacemaker fence agents <pacemaker-fence-agents>
:::

* {ref}`Introduction to High Availability <intro-to-high-availability>`



## Key concepts

Pacemaker manages clustered services using agents. Learn more about the different agents and what they do.

* {ref}`Pacemaker resource agents <pacemaker-resource-agents>`
* {ref}`Pacemaker fence agents <pacemaker-fence-agents>`



## `crmsh` migration

In Ubuntu 23.04 (Lunar) and onward, `pcs` became the recommended and supported tool for managing Pacemaker clusters. The 23.04 release is the last release where `crmsh` is available.

To migrate from `crmsh` to `pcs`, refer to our reference table of {ref}`corresponding commands <migrate-from-crmsh-to-pcs>`.

* {ref}`Migrate from crmsh to pcs <migrate-from-crmsh-to-pcs>`


## DRBD

Distributed Replicated Block Device (DRBD) mirrors block devices between multiple hosts. This guide shows how to install and configure a DRBD.

* {ref}`Install a Distributed Replicated Block Device (DRBD) <install-drbd>`
