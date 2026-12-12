# TODO
# - allow to use systemd-enabled version without systemd running
# - modules can be put to subpackages
#
# Conditional build:
%bcond_without	libseat		# systemd-logind/elogind/seatd integration via libseat
%bcond_without	dbus		# DBus integration
%bcond_without	unifont		# Unifont backend
%bcond_without	tests		# unit tests

Summary:	Simple terminal emulator based on Linux Kernel Mode Setting (KMS)
Summary(pl.UTF-8):	Prosty emulator terminala oparty na linuksowym KMS (Kernel Mode Setting)
Name:		kmscon
Version:	10.1.3
Release:	1
License:	MIT (code), OFL v1.1 (Unifont)
Group:		Applications/Terminal
#Source0Download: https://github.com/kmscon/kmscon/releases
Source0:	https://github.com/kmscon/kmscon/archive/v%{version}/%{name}-%{version}.tar.gz
# Source0-md5:	3579123df763c77da950de7e5faf52a4
Patch0:		%{name}-libdrm.patch
URL:		https://www.freedesktop.org/wiki/Software/kmscon/
BuildRequires:	EGL-devel
BuildRequires:	OpenGLESv2-devel >= 2
BuildRequires:	Mesa-libgbm-devel
%{?with_tests:BuildRequires:	check-devel}
%{?with_dbus:BuildRequires:	dbus-devel}
BuildRequires:	docbook-dtd42-xml
BuildRequires:	docbook-style-xsl-nons
BuildRequires:	fontconfig-devel >= 2.16.0
BuildRequires:	freetype-devel >= 2
BuildRequires:	gcc >= 5:3.2
# test_issue segfaults with no /etc/issue
%{?with_tests:BuildRequires:	issue}
BuildRequires:	libdrm-devel
%{?with_libseat:BuildRequires:	libseat-devel}
BuildRequires:	libtsm-devel >= 4.8.0
BuildRequires:	libxslt-progs
BuildRequires:	meson >= 1.1
# tic
BuildRequires:	ncurses
BuildRequires:	ninja >= 1.5
BuildRequires:	pango-devel
BuildRequires:	python3 >= 1:3
BuildRequires:	rpmbuild(macros) >= 2.042
BuildRequires:	systemd-devel
BuildRequires:	udev-devel >= 1:172
BuildRequires:	xorg-lib-libxkbcommon-devel >= 0.5.0
BuildRequires:	zlib-devel
Requires:	fontconfig >= 2.16.0
Requires:	libtsm%{?_isa} >= 4.8.0
Requires:	udev-libs%{?_isa} >= 1:172
Requires:	xorg-lib-libxkbcommon%{?_isa} >= 0.5.0
Obsoletes:	kmscon-devel < 8
Obsoletes:	kmscon-libs < 8
Obsoletes:	kmscon-static < 8
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%if %{with tests}
%define		filterout_cpp	-DNDEBUG
%endif

%description
Kmscon is a simple terminal emulator based on Linux kernel mode
setting (KMS). It is an attempt to replace the in-kernel VT
implementation with a userspace console.

%description -l pl.UTF-8
Kmscon to prosty emulator terminala oparty na linuksowym KMS (kernel
mode setting - ustawianiu trybów w jądrze). Jest to próba zastąpienia
implementacji VT z jądra konsolą w przestrzeni użytkownika.

%prep
%setup -q
%patch -P0 -p1

%build
%meson \
	-Ddbus=%{__enabled_disabled dbus} \
	-Ddocs=enabled \
	-Dfont_freetype=enabled \
	-Dfont_pango=enabled \
	-Dfont_psf=enabled \
	-Dfont_unifont=%{__enabled_disabled unifont} \
	-Dlibseat=%{__enabled_disabled libseat} \
	-Drenderer_gltex=enabled \
	%{!?with_tests:-Dtests=false} \
	-Dvideo_fbdev=enabled \
	-Dvideo_drm2d=enabled \
	-Dvideo_drm3d=enabled \

%meson_build

%if %{with tests}
%meson_test
%endif

%install
rm -rf $RPM_BUILD_ROOT

%meson_install

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc COPYING NEWS.md README.md
%attr(755,root,root) %{_bindir}/kmscon
%attr(755,root,root) %{_bindir}/kmscon-launch-gui
%dir %{_libdir}/kmscon
%{_libdir}/kmscon/mod-drm3d.so
%{_libdir}/kmscon/mod-freetype.so
%{_libdir}/kmscon/mod-gltex.so
%{_libdir}/kmscon/mod-pango.so
%{_libdir}/kmscon/mod-psf.so
%{_libdir}/kmscon/mod-unifont.so
%{_datadir}/terminfo/k/kmscon
%dir %{_sysconfdir}/kmscon
%{systemdunitdir}/kmscon.service
%{systemdunitdir}/kmsconvt@.service
%{_prefix}/lib/pam.d/kmscon
%{_mandir}/man1/kmscon.1*
%{_mandir}/man5/kmscon.conf.5*
