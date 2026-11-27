```{tags}
Index,
Networking
```

(time)=
# Time

## Time synchronization

The Network Time Protocol (NTP) synchronizes time over a network. Ubuntu uses `chrony` by default to handle this. However, users can install and use `timedatectl`/`timesyncd` instead if preferred.

:::{toctree}
:hidden:
:titlesonly:
:caption: How-to

Time sync with chrony <chrony-client>
Time sync with timedatectl and timesyncd <timedatectl-and-timesyncd>
Serving time with chrony <serve-ntp-with-chrony>
:::

:::{toctree}
:hidden:
:titlesonly:
:caption: Explanation

Time synchronization <about-time-synchronization>
:::

* {ref}`Time sync with chrony <chrony-client>`
* {ref}`Time sync with timedatectl and timesyncd <timedatectl-and-timesyncd>`
* {ref}`Serving time with chrony <serve-ntp-with-chrony>`


* {ref}`About time synchronization <about-time-synchronisation>` discusses the Network Time Protocol (NTP) and how it works
