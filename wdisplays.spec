Summary:	Application for configuring displays in Wayland compositors
Name:		wdisplays
Version:	1.3.0
Release:	1
License:	GPL v3+
Group:		Applications
Source0:	https://github.com/artizirk/wdisplays/archive/%{version}/%{name}-%{version}.tar.gz
# Source0-md5:	14e12f802d910fd4ffc776195fc53964
URL:		https://github.com/artizirk/wdisplays/
BuildRequires:	gtk+3-devel >= 3.24
BuildRequires:	libepoxy-devel
BuildRequires:	meson
BuildRequires:	ninja
BuildRequires:	pkgconfig
BuildRequires:	rpmbuild(macros) >= 2.042
BuildRequires:	wayland-devel
BuildRequires:	wayland-protocols >= 1.17
Requires(post,postun):	desktop-file-utils
Requires(post,postun):	gtk-update-icon-cache
Requires:	gtk+3 >= 3.24
Requires:	hicolor-icon-theme
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
wdisplays is a graphical application for configuring displays in
Wayland compositors. It should work in any compositor that implements
the wlr-output-management-unstable-v1 protocol. Compositors that are
known to support the protocol are Sway and Wayfire. The goal of this
project is to allow precise adjustment of display settings in kiosks,
digital signage, and other elaborate multi-monitor setups.

%prep
%setup -q

%build
%meson

%meson_build

%install
rm -rf $RPM_BUILD_ROOT
%meson_install

%clean
rm -rf $RPM_BUILD_ROOT

%post
%update_desktop_database_post
%update_icon_cache hicolor

%postun
%update_desktop_database_postun
%update_icon_cache hicolor

%files
%defattr(644,root,root,755)
%doc CHANGELOG.md README.md
%attr(755,root,root) %{_bindir}/wdisplays
%{_desktopdir}/network.cycles.wdisplays.desktop
%{_datadir}/glib-2.0/schemas/network.cycles.wdisplays.gschema.xml
%{_iconsdir}/hicolor/scalable/apps/network.cycles.wdisplays.svg
