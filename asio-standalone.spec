%global tag_version 1-38-2
Name:           asio-standalone
Version:        1.38.2
Release:        1%{?dist}
Summary:        Standalone Asio C++ library (no Boost)
License:        BSL-1.0
URL:            https://think-async.com/
Source0:        https://github.com/chriskohlhoff/asio/archive/refs/tags/asio-%{tag_version}.tar.gz
BuildArch:      noarch

BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  libtool
BuildRequires:  make
BuildRequires:  pkgconfig

Conflicts:      asio-devel

%description
Standalone Asio header-only library without Boost dependency.

%prep
%autosetup -n asio-asio-%{tag_version}

%build
./autogen.sh
%configure --without-boost
%make_build

%install
%make_install

rm -rf %{buildroot}%{_datadir}/doc/asio

%files
%license LICENSE_1_0.txt
%{_includedir}/asio.hpp
%{_includedir}/asio/
%{_datadir}/pkgconfig/asio.pc

%changelog
* Wed Dec 02 2026 Ranjith Hegde <mayafluxcollective@proton.me> - 1.38.2-1
- Update to 1.38.2, whose archive keeps the sources at its top level
- Drop the pkgconfig relocation, the file now installs under the datadir

* Sun Mar 22 2026 Ranjith Hegde <mayafluxcollective@proton.me> - 1.30.2-2
- Initial standalone build for MayaFlux (No-Boost)
