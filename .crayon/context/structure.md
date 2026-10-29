# Documentation structure

Scope: full read of `docs/`, `README.md`, `CONTRIBUTING.md`. This repository holds documentation only — there is no product code root — so no code-versus-docs comparison was possible (see section 3).

## 1. Documentation topology

- Entry points: `README.md` (79 words, points to `CONTRIBUTING.md`, which points to `docs/contributing/`) and `docs/index.md`, which opens with "still under construction" and redirects readers to the legacy Desktop and Server sites.
- `docs/index.md` has a hidden navigation toctree of 18 sections: Try Ubuntu, `installation/`, `learn-cli/`, `graphical-interface/`, `software/`, `system-management/`, `storage/`, `networking/`, `authentication/`, `servers/`, `virtualization/`, `windows-integration/`, `accessibility/`, `security/`, `performance/`, `identity-management/`, `clouds/`, `high-availability/`; a second toctree holds `glossary` and `contributing/index`.
- The visible index regroups these under different headings (Software management, Services, Virtualization and containers, Enterprise, Project and community), so the sidebar and the page body do not match one-to-one.
- Each section has an `index.md` landing page with sub-landings (e.g. `networking/dhcp/`, `security/vpns/wireguard-vpn/`, `windows-integration/active-directory/samba/`). Hierarchy is subject-based and mostly 2–3 levels deep.
- Navigation weaknesses for a new reader: `authentication/` (smart cards only) sits apart from `identity-management/` and `security/`; `servers/` mixes mail and web services; `networking/` also holds file sharing (NFS, FTP, CUPS) while Samba lives in `windows-integration/`; `high-availability/` and `clouds/` are tiny top-level sections; `Software` vs `Software management` and `system-utilities` overlap.
- `docs/topics.md` links only `_tags/tagsindex.md`, is not in any active toctree, and the tags toctree is commented out in `index.md`.
- Support directories (`reuse/`, `images/`, `_static/`, `_templates/`) are infrastructure, not navigable content.

## 2. Diátaxis coverage and balance

- **How-to** dominates: nearly every server section is install/configure procedures (`servers/`, `networking/`, `storage/`, `identity-management/`, `virtualization/`, `accessibility/`).
- **Explanation** is present per section as `intro-to-*` / `about-*` pages (e.g. `identity-management/kerberos/intro-to-kerberos.md`, `storage/about-lvm.md`), but absent in `high-availability/` (one weak page), `servers/mail-services/`, and `authentication/`.
- **Reference** is thin and scattered: `learn-cli/cli-cheatsheet.md`, `installation/system-requirements.md`, `performance/optimization/tuned-profiles.md`, `accessibility/dbus/`, `system-management/system-utilities/sudo-rs.md`; plus the 500-entry `glossary.md`.
- **Tutorial** is rare: `learn-cli/` (3 pages), `installation/install-ubuntu-desktop.md`, `install-ubuntu-server.md`, `try-ubuntu-desktop.md`, `software/managing-software.md`, `accessibility/.../get-started-with-the-screen-reader.md`, `virtualization/containers/run-rocks-on-your-server.md`, `performance/observability/set-up-your-lma-stack.md`.
- Mixed-purpose / misplaced pages: `learn-cli/the-linux-command-line-for-beginners.md` (tutorial + reference + security notes), `learn-cli/terminal-multiplexers.md` (tagged reference, mostly procedure), `software/managing-software.md`, `security/firewalls.md`, `security/vpns/install-openvpn.md`, `networking/network-tools/about-dpdk.md`, `virtualization/virtual-machines/qemu.md`, `libvirt.md`, `lxd.md`, `storage/databases/install-mysql.md`, `installation/advanced-installation/*ibm-z*`, the two smart-card pages (`authentication/smart-cards/smart-card-authentication.md` and `log-in-using-a-smart-card.md`, overlapping).
- `docs/index.md` states the set follows Diátaxis, but navigation is organized by subject, not by the four categories; the only Diátaxis signal is page tags.

## 3. Coverage gaps (code versus docs)

No code root exists in this repository (docs-only: `README.md`, `CONTRIBUTING.md`, `Makefile`, `docs/`), so no product capability could be compared against the prose. By the skill's rules, no `[CODE↔DOCS GAP]` findings are asserted. Documentation-internal gaps are in section 4. Only one content-versus-navigation gap is stated here without a code claim: `installation/autoinstallation/index.md` consists of "Placeholder for Subiquity docs" with an empty hidden toctree, so the autoinstall workflow is undiscoverable here beyond external links.

## 4. Structural gaps and risks

Unresolved cross-references (the `{ref}` target has no `(label)=` definition anywhere in `docs/`, verified by search):

- `cloud-images` from `clouds/index.md` (page defines `find-cloud-images`).
- `introduction-to-ebpf` from `performance/debugging/index.md` (page defines `ebpf`).
- `about-time-synchronisation` from `networking/intro-to-networking.md`, `networking/time/index.md`, `identity-management/kerberos/install-a-kerberos-server.md` (anchor is `about-time-synchronization`).
- `basic-installation` from `installation/advanced-installation/index.md`.
- `create-vms-with-multipass` from `virtualization/virtual-machines/qemu.md`, `vm-tooling/libvirt.md`, `vm-tools-in-the-ubuntu-space.md` (anchor is `multipass`).
- `command-line-cheat-sheet` from `learn-cli/welcome-to-the-terminal.md` (page is `cli-cheatsheet`).

Other risks:

- `installation/advanced-disk-setup-features.md` is reachable only via a reference from `install-ubuntu-desktop.md`, not a toctree.
- `docs/topics.md` and tag indexing are orphaned.
- Concepts used but weakly explained: Pacemaker/Corosync (`high-availability/intro-to-high-availability.md` is mostly pasted quotation), SIDs/idmap before the AD join how-tos, PKCS#11/p11-kit in smart-card pages.
- Stale/legacy content with no deprecation marker or archive section: Nagios 3, DPDK 16.04, 20.04 IBM Z installs, NT4 PDC, `isc-dhcp-server` (warned but fully documented).
- Release-version contradictions across pages (24.04 vs 26.04; `noble` vs `resolute`) with no single place stating the target release.
- Repository metadata still points at the old repository: `contributing/contributors.md` links `ubuntu-server-documentation`, and one PR label/link number mismatch (#113 vs #130).
- Related pages are poorly cross-linked: `security/user-management.md` vs `identity-management/`, `security/ssh/` vs `authentication/`, `networking/sharing/install-nfs.md` vs `windows-integration/active-directory/samba/`.
- Unsafe example secrets and credentials in procedures (`high-availability/install-drbd.md`, `servers/mail-services/install-exim4.md`, `install-postfix.md`, `storage/iscsi-initiator-or-client.md`).

## 5. Prioritized improvements

1. Fix the six unresolved cross-references listed in section 4 (add or rename labels) — small effort, restores navigation on landing pages.
2. Replace the `docs/index.md` "under construction" banner and TODOs with a finished landing; align toctree and visible grouping; wire in `topics.md`/tags or remove it.
3. Complete or remove `installation/autoinstallation/index.md`, and link `advanced-disk-setup-features.md` from the installation landing.
4. Add a deprecation/archive treatment (admonition or "Legacy" section) for Nagios 3, DPDK 16.04, NT4 PDC, ISC DHCP, 20.04 IBM Z pages; and state one target release across `system-requirements.md`, `managing-software.md`, and `create-a-bootable-usb-stick.md`.
5. Split mixed-purpose pages (`qemu.md`, `libvirt.md`, `firewalls.md`, `install-openvpn.md`, `about-dpdk.md`, the two smart-card pages) into how-to + explanation/reference, and rewrite `high-availability/intro-to-high-availability.md` as original explanation.

Limitations: every prose file was read, but code-versus-docs coverage was not assessed because the repository has no product code; image-only content and the build configuration beyond navigation facts were not analyzed. Cross-reference verification used label-definition search only.
