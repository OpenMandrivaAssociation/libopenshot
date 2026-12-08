%define _disable_ld_no_undefined 1
%define major	34
%define oldlibname %mklibname openshot
%define olderlibname %mklibname openshot 25
%define libname	%mklibname openshot %{major}
%define devname	%mklibname openshot -d

%define with_ruby	1

Name:		libopenshot
Version:	1.3.0
Release:	1
Summary:	Library for creating and editing videos
License:	LGPLv3+
Group:		System/Libraries
URL:		https://www.openshot.org/
Source0:	https://github.com/OpenShot/libopenshot/archive/v%{version}/%{name}-%{version}.tar.gz
# Local helpers named lerp() clash with std::lerp once libstdc++ math.h
# imports it. Cooker builds this tree as C++20.
Patch0:		libopenshot-1.3.0-lerp.patch
# QOpenGLWidget is not provided by Qt6::Widgets.
Patch1:		libopenshot-1.3.0-qt6-opengl.patch
# Qt6 QImage::bytesPerLine() is qsizetype. Clang rejects that in an int initializer.
Patch2:		libopenshot-1.3.0-qt6-qsizetype.patch

BuildRequires:	cmake
BuildRequires:	ninja
BuildRequires:	doxygen
BuildRequires:	pkgconfig(babl-0.1) >= 0.1.100
BuildRequires:	pkgconfig(jsoncpp)
BuildRequires:  pkgconfig(opencv5)
BuildRequires:  pkgconfig(protobuf)
BuildRequires:	swig
BuildRequires:	ffmpeg-devel
%if %{with_ruby}
BuildRequires:	pkgconfig(ruby)
%endif
BuildRequires:	openshot-audio-devel >= 1.2.0
# OpenShotAudioConfig.cmake calls find_dependency(ALSA).
BuildRequires:	pkgconfig(alsa)
BuildRequires:	pkgconfig(python3)
BuildRequires:  python%{pyver}dist(setuptools)
#BuildRequires:	pkgconfig(UnitTest++)
BuildRequires:	pkgconfig(Qt6Core)
BuildRequires:	pkgconfig(Qt6Gui)
BuildRequires:	pkgconfig(Qt6Widgets)
BuildRequires:	pkgconfig(Qt6Svg)
BuildRequires:	pkgconfig(Qt6OpenGL)
BuildRequires:	pkgconfig(Qt6OpenGLWidgets)
BuildRequires:	pkgconfig(vulkan)
BuildRequires:	/usr/bin/glslangValidator
BuildRequires:	pkgconfig(libpipewire-0.3)
BuildRequires:	pkgconfig(libspa-0.2)
BuildRequires:	pkgconfig(gio-2.0)
BuildRequires:	pkgconfig(gio-unix-2.0)
BuildRequires:  pkgconfig(zlib)

%description
OpenShot Library (libopenshot) is an open-source project
dedicated to delivering high quality video editing, animation,
and playback solutions to the world. For more information
visit <http://www.openshot.org/>.

#----------------------------------------------------

%package -n	%{libname}
Summary:	OpenShot Library
Group:		System/Libraries
%rename		%{oldlibname}
%rename		%{olderlibname}
# GetVersion() is new in libopenshot-audio 1.2.0. The SONAME is still .so.10.
Requires:	%{mklibname openshot-audio 10} >= 1.2.0
# Vulkan is dlopened. The editor still runs on the CPU without it.
Recommends:	%{mklibname vulkan 1}

%description -n	%{libname}
OpenShot Library (libopenshot) is an open-source project
dedicated to delivering high quality video editing, animation,
and playback solutions to the world. For more information
visit <http://www.openshot.org/>.
This package contains library files for %{name}.

#----------------------------------------------------

%package -n	%{devname}
Summary:	Development files for %{name}
Group:		Development/C
Requires:	%{libname} = %{EVRD}
Provides:	%{name}-devel = %{EVRD}
Provides:	openshot-devel = %{EVRD}

%description -n	%{devname}
The %{devname} package contains libraries and header files for
developing applications that use %{name}.

#----------------------------------------------------

%package -n	python-%{name}
Summary:	Python 3 bindings for %{name}
Group:		Development/Python

%description -n	python-%{name}
The python-%{name} package contains python 3 bindings for
applications that use %{name}.

#----------------------------------------------------
%if %{with_ruby}
%package -n	ruby-%{name}
Summary:	Ruby bindings for %{name}
Group:		Development/Ruby

%description -n	ruby-%{name}
The ruby-%{name} package contains ruby bindings for
applications that use %{name}.
%endif
#----------------------------------------------------

%prep
%autosetup -p1
%cmake \
	-DENABLE_MAGICK=OFF \
	-DBUILD_TESTING=OFF \
	-DENABLE_GPU_FRAME=ON \
	-DUSE_QT6=ON \
	-G Ninja

%build
export LD_LIBRARY_PATH=$(pwd)/build/src:$LD_LIBRARY_PATH
%ninja_build -C build

%install
%ninja_install -C build

%files -n %{libname}
%{_libdir}/libopenshot.so.%{major}
%{_libdir}/libopenshot.so.%{version}
%{_libdir}/libopenshot-wayland-capture.so
%{_docdir}/libopenshot/
#{_libdir}/libopenshot_protobuf.so.%{version}
#{_libdir}/libopenshot_protobuf.so.%{major}


%files -n %{devname}
%doc AUTHORS
%{_includedir}/%{name}/
%{_libdir}/libopenshot.so
#{_libdir}/libopenshot_protobuf.so

%files -n python-%{name}
%doc AUTHORS
%{python3_sitearch}/*

%if %{with_ruby}
%files -n ruby-%{name}
%{ruby_vendorarchdir}/*
%endif
