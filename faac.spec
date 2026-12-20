Name:           faac
Version:        3.1
Release:        %{autorelease}
Summary:        Encoder and encoding library for MPEG2/4 AAC

License:        LGPL-2.1-or-later
URL:            http://www.audiocoding.com/
Source0:        https://github.com/FreewareAdvancedAudio/faac/archive/%{name}-%{version}/%{name}-%{version}.tar.gz

BuildSystem:    meson
BuildOption(conf): --default-library=shared
# Disable faad3 for now
BuildOption(conf): -Ddecoder=false
BuildRequires:  gcc

%description
FAAC is an AAC audio encoder. It currently supports MPEG-4 LTP, MAIN and LOW
COMPLEXITY object types and MAIN and LOW MPEG-2 object types. It also supports
multichannel and gapless encoding.

%package devel
Summary:        Development libraries of the FAAC AAC encoder
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description devel
FAAC is an AAC audio encoder. It currently supports MPEG-4 LTP, MAIN and LOW
COMPLEXITY object types and MAIN and LOW MPEG-2 object types. It also supports
multichannel and gapless encoding.

This package contains development files and documentation for libfaac.

%prep
%autosetup -p1 -n %{name}-%{name}-%{version}
#fix encoding
%{_bindir}/iconv -f iso8859-1 -t utf-8 AUTHORS > AUTHORS.conv && touch -r AUTHORS AUTHORS.conv && %{_bindir}/mv -f AUTHORS.conv AUTHORS

%files
%doc AUTHORS ChangeLog README.md docs/*
%license COPYING
%{_bindir}/*
%{_libdir}/libfaac.so.*
%{_libdir}/libfaam.so.*
%{_libdir}/libfaar.so.*
%{_mandir}/man1/faac.*
%{_mandir}/man1/faam.*
%{_mandir}/man1/faar.*

%files devel
%{_libdir}/cmake/faac/
%{_libdir}/pkgconfig/faac.pc
%{_libdir}/pkgconfig/faam.pc
%{_libdir}/pkgconfig/faar.pc
%{_libdir}/libfaac.so
%{_libdir}/libfaam.so
%{_libdir}/libfaar.so
%{_includedir}/*.h

%changelog
%autochangelog