Name:           aria2c
Version:        1.37.0
Release:        1%{?dist}
Summary:        A lightweight multi-protocol & multi-source command-line download utility

License:        GPLv2
URL:            https://aria2.github.io/
Source0:        aria2-1.37.0.tar.gz

BuildRequires:  gcc-c++, make, autoconf, automake, libtool, openssl-devel, libxml2-devel, sqlite3-devel, libexpat-devel

%description
aria2 is a lightweight multi-protocol & multi-source command-line download utility.

%prep
%setup -q -n aria2-%{version}

%build
%configure
make %{?_smp_mflags}

%install
%make_install

%files
/usr/bin/aria2c
%{_datadir}/doc/aria2/*
%{_datadir}/locale/*/LC_MESSAGES/aria2.mo
%{_mandir}/man1/aria2c.1.gz
%{_mandir}/*/man1/aria2c.1.gz

%changelog
* Mon Jun 15 2026 Oskar <ziucik150@gmail.com> - 1.37.0-1
- Initial build via rpmbuild
