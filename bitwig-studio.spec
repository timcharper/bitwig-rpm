%undefine _missing_build_ids_terminate_build
%define debug_package %{nil}
%define _build_id_links none

Name:           bitwig-studio
Version:        %{version}
Release:        1%{?dist}
Summary:        Bitwig Studio - Digital Audio Workstation

License:        Proprietary
URL:            https://www.bitwig.com/
Source0:        bitwig-studio-%{version}.deb

BuildRequires:  binutils, tar, zstd
Requires:       pipewire-jack-audio-connection-kit
Requires:       libzstd
Requires:       libX11
Requires:       libXcursor
Requires:       libXext
Requires:       libXi
Requires:       libXinerama
Requires:       libXrandr
Requires:       libXrender
Requires:       libXcomposite
Requires:       libXdamage
Requires:       libXfixes
Requires:       libxcb
Requires:       fontconfig
Requires:       freetype
Requires:       libglvnd-glx
Requires:       libglvnd-egl
Requires:       libxkbcommon
Requires:       libwayland-client
Requires:       libwayland-egl
Requires:       libwayland-cursor
Requires:       alsa-lib
Requires:       dbus-libs
Requires:       libXau
Requires:       libXdmcp

%description
Bitwig Studio is a professional digital audio workstation.

%prep
# No source code to prep, we just need the deb
mkdir -p %{name}-%{version}
cd %{name}-%{version}
cp %{SOURCE0} .

%build
cd %{name}-%{version}
ar x bitwig-studio-%{version}.deb
# Extract whatever data archive exists (could be xz, gz, or zst)
if [ -f data.tar.zst ]; then
    tar --use-compress-program=unzstd -xf data.tar.zst
elif [ -f data.tar.xz ]; then
    tar -xf data.tar.xz
else
    tar -xf data.tar.gz
fi

%install
export QA_RPATHS=0x0002
cd %{name}-%{version}
mkdir -p %{buildroot}
cp -r opt %{buildroot}/
cp -r usr %{buildroot}/

%files
/opt/bitwig-studio
/usr/bin/bitwig-studio
/usr/share/applications/com.bitwig.BitwigStudio.desktop
/usr/share/icons/hicolor/*/apps/com.bitwig.BitwigStudio.*
/usr/share/icons/hicolor/scalable/mimetypes/com.bitwig.BitwigStudio.*
/usr/share/metainfo/com.bitwig.BitwigStudio.appdata.xml
/usr/share/mime/packages/com.bitwig.BitwigStudio.xml

%changelog
* Sat Apr 25 2026 Tim - 6.0-1
- Initial build for Fedora 44
