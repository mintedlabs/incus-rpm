Name:           incus-ui
# The UI Zabbly builds with the Incus 7.0 LTS (INCUS_UI_CANONICAL_TAG on zabbly/incus's
# lts-7.0 branch). Upstream doesn't sign its tags or tarballs, so the sha256 is the only
# check; update it with the Version.
Version:        0.23.1.3
%global source0_sha256 c35cc3fa731f1f93079b71e557a995e47882a089bff874178e5df8f319489391
Release:        1%{?dist}
Summary:        Incus web interface
License:        GPL-3.0-only
URL:            https://github.com/zabbly/incus-ui-canonical
Source0:        https://github.com/zabbly/incus-ui-canonical/archive/refs/tags/incus-%{version}.tar.gz#/%{name}-%{version}.tar.gz
Source1:        incus-ui.conf
BuildRequires:  systemd-rpm-macros
BuildRequires:  git
BuildRequires:  npm
BuildRequires:  yarnpkg
BuildArch:      noarch

%description
Incus web interface.

%prep
echo '%{source0_sha256}  %{SOURCE0}' | sha256sum -c -
%autosetup -n incus-ui-canonical-incus-%{version}

# See https://github.com/zabbly/incus/blob/2efccf9de6d2245b8c4f2b3203e94613b973cf24/.github/workflows/builds.yml#L366C11-L366C79
find . -type f \( -name "*.ts" -o -name "*.tsx" -o -name "*.scss" \) -exec sed -i '
  s,devlxd,guestapi,g;
  s,dev/lxd,dev/incus,g;
  s,LXD,Incus,g;
  s,Lxd,Incus,g;
  s,lxd,incus,g;
  ' {} \;

# Fetches the npm dependencies at the versions yarn.lock pins, so this build needs the network.
yarn install --ignore-scripts --frozen-lockfile

# vite.config.ts runs `git rev-parse --short HEAD`; the release tarball has no .git
git init -q && git -c user.name=rpm -c user.email=rpm@localhost commit -q --allow-empty -m "incus-%{version}"

%build
yarn build

%install
rm -rf %{buildroot}
install -dm755 %{buildroot}%{_datadir}/%{name}
cp -dR --preserve=timestamps build/ui/* %{buildroot}%{_datadir}/%{name}/
install -D -m0644 %{SOURCE1} %{buildroot}%{_unitdir}/incus.service.d/incus-ui.conf

%files
%{_datadir}/%{name}
%{_unitdir}/incus.service.d/incus-ui.conf

%changelog
* Wed Mar 25 2026 localhost <root@localhost> - 0.19.9-1
- Initial RPM packaging
