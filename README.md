# incus-rpm

RPM specs for [Incus](https://linuxcontainers.org/incus/) 7.0 LTS and its web UI on Fedora,
built by COPR: [azevedof/incus](https://copr.fedorainfracloud.org/coprs/azevedof/incus/).

```
dnf copr enable azevedof/incus
dnf install incus incus-ui
```

- `incus.spec`: Fedora Rawhide's incus spec at the 7.0 LTS release. `%prep` checks the release
  tarball against a pinned sha256 and upstream's GPG signature (`stgraber.asc`); Go modules are
  vendored in the tarball, so it builds offline.
- `incus-ui.spec`: the UI Zabbly ships with 7.0 LTS (zabbly/incus-ui-canonical), sha256-pinned;
  `yarn install --frozen-lockfile` fetches its npm dependencies, so its build needs the network.

A bump is a new `Version` and `source0_sha256` in the spec. COPR rebuilds on every push to `main`
(`.copr/Makefile`, method make_srpm).

Packaging files are MIT (LICENSE). Incus is Apache-2.0, the UI GPL-3.0-only.
