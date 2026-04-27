%bcond_without tests
%bcond_without docs

Name:           libraqm
Version:        0.10.1
Release:        1%{?dist}
Summary:        Complex text layout library
Summary(ru):    Библиотека сложной текстовой верстки
License:        MIT
URL:            https://github.com/HOST-Oman/libraqm
Source0:        %{url}/releases/download/v%{version}/raqm-%{version}.tar.xz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  gcc
BuildRequires:  meson
BuildRequires:  pkgconfig(freetype2)
BuildRequires:  pkgconfig(fribidi)
BuildRequires:  pkgconfig(harfbuzz)

%if %{with docs}
BuildRequires:  gtk-doc
%endif

%description
Library that encapsulates the logic for complex text layout and provides a
convenient API.

%description -l ru
Библиотека, реализующая логику сложной текстовой верстки и предоставляющая
удобный API.

%package        devel
Summary:        Development files for libraqm
Summary(ru):    Файлы для разработки libraqm
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description -n %{name}-devel
Headers and pkg-config metadata for developing with libraqm.

%description -l ru -n %{name}-devel
Заголовочные файлы и метаданные pkg-config для разработки с libraqm.

%package        docs
Summary:        libraqm documentation
Summary(ru):    Документация libraqm
BuildArch:      noarch

%description -n %{name}-docs
Documentation files for libraqm.

%description -l ru -n %{name}-docs
Файлы документации для libraqm.

%prep
%autosetup -p1 -n raqm-%{version}

%build
%meson \
%if %{with docs}
    -Ddocs=true
%else
    -Ddocs=false
%endif
%meson_build

%install
%meson_install

# RU: Удаляем .la и .a.
# EN: Remove .la and .a files.
rm -f %{buildroot}%{_libdir}/*.{la,a} 2>/dev/null || :

%{_fixperms} %{buildroot}/*

%check
%if %{with tests}
export LC_ALL=C.utf8
%meson_test
%endif

%ldconfig_scriptlets

%files
%license COPYING
%{_libdir}/libraqm.so.*

%files devel
%{_includedir}/raqm.h
%{_includedir}/raqm-version.h
%{_libdir}/libraqm.so
%{_libdir}/pkgconfig/raqm.pc

%files docs
%doc AUTHORS NEWS README.md
%if %{with docs}
%{_datadir}/gtk-doc/html/raqm
%endif

%changelog
* Mon Jan 12 2026 NiceOS Team <niceos@ncsgp.ru> - 0.10.1-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
