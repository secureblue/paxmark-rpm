Name:           paxmark
Version:        0.1.0
Release:        1
Summary:        Update PaX markings for use with OpenPaX and other patches

SourceLicense:  MIT
License:        %{shrink:
(Apache-2.0 OR MIT) AND
(Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT) AND
MIT
}
# LICENSE.dependencies contains a full license breakdown

URL:            https://github.com/edera-dev/paxmark
Source:         %{url}/archive/v%{version}.tar.gz

BuildRequires:  cargo-rpm-macros

%description
A utility for setting PaX markings on binaries.

%prep
%autosetup -p1
%cargo_prep

%generate_buildrequires
%cargo_generate_buildrequires -t

%build
%cargo_build
%{cargo_license_summary}
%{cargo_license} > LICENSE.dependencies

%install
install -Dp -m 0755 -t %{buildroot}%{_bindir} target/rpm/%{name}

%check
%cargo_test

%files
%license COPYING
%license LICENSE.dependencies
%doc README.md
%{_bindir}/%{name}

%changelog
* Mon Dec 07 2026 Daniel Hast <hast.daniel@protonmail.com> - v0.1.0-1
- Initial RPM release
