# Documentation style profile

Scope: full read of all prose files (.md/.rst/.txt) under `docs/`, plus `README.md` and `CONTRIBUTING.md` (~390 files, MyST Markdown throughout; `docs/reuse/*.txt` are include fragments). The corpus merges the former Ubuntu Desktop and Ubuntu Server documentation, so voice varies by origin.

## 1. Voice & tone

- Second person ("you") dominates; "we" appears in tutorials and older server pages ("Let's create our first principal.", `identity-management/kerberos/install-a-kerberos-server.md`).
- Imperative in procedures ("At a terminal prompt, run the following command", `networking/network-tools/install-dns.md`); declarative in explanation and reference pages.
- Tone is practical and friendly-technical. Contributor docs are explicitly welcoming ("We hope to make it as easy as possible", `contributing/index.md`) and ask for "light humour", no emoji (`contributing/writing-guidance.md`).
- Legacy server pages slip into casual asides: "Now you're done!" (`identity-management/openldap/replication.md`), "Problem solved!" (`windows-integration/active-directory/join-a-forest-with-the-rid-backend.md`), "The good news is" (`networking/network-tools/dpdk-with-open-vswitch.md`, `software/updates/about-apt-upgrade-and-phased-updates.md`).
- Passive voice is common in reference pages (D-Bus interface docs, `accessibility/dbus/`).

## 2. Audience assumptions

- Two audiences coexist. Desktop/end-user pages (`accessibility/`, `graphical-interface/`, `learn-cli/`, `installation/install-ubuntu-desktop.md`) assume little: they use GUI labels (`{guilabel}`, `{menuselection}`), screenshots, and reassurance ("Don't worry: Ubuntu makes the process very easy").
- Server/admin pages (`identity-management/`, `networking/`, `security/`, `virtualization/`, `storage/`, `windows-integration/`) assume a CLI-fluent sysadmin who knows protocols (LDAP, Kerberos, DHCP, SAN). Jargon is often used before being defined; acronyms are usually left to the glossary and `{term}` links.
- `learn-cli/` is the only section explicitly written for novices and flags ambiguous terms (e.g. "root" as `/` vs superuser).
- Some pages target one release (Ubuntu 24.04/26.04) without saying so consistently.

## 3. Formatting conventions

Documented rules (`contributing/writing-guidance.md`): US English; filenames/commands in backticks; alt text on every image; expand acronyms on first use and add them to the glossary; link first mention of a package; do not skip heading levels; repeated `1.` for numbered lists; colon-fence (`:::`) admonitions; version differences in admonitions or release tabs (newest first, `sync`); SMOG/Flesch–Kincaid below grade 11; valid terms added alphabetically to `.custom_wordlist.txt`.

Observed in practice:

- Pages start with YAML `myst.html_meta.description` frontmatter (landing pages often omit it), an anchor `(label)=`, an H1, then a fenced `{tags}` block.
- Commands use `{terminal}` with `:copy:`, `:user:`, `:host:`, `:dir:`; output uses `:output-only:`. Older pages still use untyped or `sh`/`bash` fences.
- Admonitions: `note`, `tip`, `warning`, `important`, `caution`, `seealso`, `dropdown`.
- Semantic roles: `{ref}`, `{term}`, `{manpage}`, `{kbd}`, `{guilabel}`, `{menuselection}`, `{lpbug}`, `{lpsrc}`, `{spellexception}`.
- Landings use a hidden `{toctree}` paired with a manual link list; tabs (`{tab-set}`) for per-release or per-OS variants.
- Tables are Markdown pipe tables or `{list-table}`. Reuse is mostly cross-reference; `{include}` is used for USB/Multipass fragments in `reuse/`.
- Heading depth is H1→H3 typically, with long pages reaching H4.

## 4. Completeness patterns

- How-tos usually give copy-ready commands plus expected output and a verification step (`networking/configuring-networks.md`, `software/updates/automatic-updates.md`).
- Reference pages list options in tables or definition lists (`performance/optimization/tuned-profiles.md`, `storage/multipath/configuring-multipath.md`).
- Troubleshooting is well covered for DNSSEC, SSSD, WireGuard, NVIDIA and Bluetooth, but absent for most other server topics.
- Edge cases and security caveats appear inconsistently: good in WireGuard and OpenSSH crypto pages, missing where example secrets are shown (`high-availability/install-drbd.md` `shared-secret "secret"`, `servers/mail-services/install-exim4.md`).
- Many pages stop at "next steps" links rather than prerequisites and rollback.

## 5. Consistency & drift

Terminology drift (pairs found):

- `Apache2` / `Apache` / `httpd`; `nginx` / `Nginx`; `PostgreSQL` / `Postgres`; `GRUB2` / `GRUB`.
- `blocklist` / `blacklist`; `filesystem` / `file system`; `smart card` / `smartcard`; `login` / `log in`; `setup` / `set-up`.
- `StartTLS` / `START_TLS`; `PresharedKey` / `PreSharedKey`; `Rock` / `ROCK`; `UVtool` / `uvtool`; `BRLTTY` / `BrlTTY`; `D-Bus` / `DBus`.
- `arm64` / `aarch64`; `amd64` / `x86_64`; `Certificate Authority` / `Certification Authority`; `macOS` / `Mac OS X`.
- British spellings leak despite the US-English rule: "virtualisation", "authorisation", "practise", `about-time-synchronisation` anchor.

Style drift: server-origin pages (older) are conversational, long, transcript-heavy and mix Diataxis modes; desktop-origin pages are shorter and more consistent. Contributor metadata still says "Ubuntu Server documentation" (`contributing/contributors.md`).

Conflicting or stale content:

- Release data disagrees within a page: `resolute`/26.04 beside `noble`/24.04 (`software/managing-software.md`); `system-requirements.md` describes 24.04 while `create-a-bootable-usb-stick.md` documents 26.04.
- Obsolete material kept: Nagios 3 (`performance/observability/install-nagios.md`), DPDK on Ubuntu 16.04 (`networking/network-tools/dpdk-with-open-vswitch.md`), NT4 PDC (`windows-integration/active-directory/samba/nt4-domain-controller-legacy.md`), 20.04 IBM Z installs.
- Unfinished text: "Placeholder for Subiquity docs" (`installation/autoinstallation/index.md`), TODOs in `index.md` and `security/dnssec/about-dnssec.md`, a truncated sentence in `performance/debugging/ebpf.md`.
- Prose typos: "the the", "use use", "also also", "one one", "login in", `secondttest`.

Strongest: `performance/debugging/about-debuginfod.md`, `security/dnssec/dnssec-troubleshooting.md`, `installation/install-ubuntu-desktop.md`, `learn-cli/the-linux-command-line-for-beginners.md`. Weakest: `installation/autoinstallation/index.md`, `high-availability/intro-to-high-availability.md` (mostly pasted quotation), `identity-management/openldap/backup-and-restore.md` (broken script), `performance/observability/set-up-your-lma-stack.md`.
