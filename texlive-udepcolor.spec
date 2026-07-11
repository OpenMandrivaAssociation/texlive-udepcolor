%global tl_name udepcolor
%global tl_revision 69701

Name:		texlive-%{tl_name}
Epoch:		1
Version:	1.0
Release:	%{tl_revision}.1
Summary:	University of Piura (UDEP) institutional and corporate colors for digital and...
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/udepcolor
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/udepcolor.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/udepcolor.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package defines University of Piura (UDEP) institutional and
corporate colors for digital and electronic media according to brand and
style guidelines published by UDEP DIRCOM. The colors have been selected
and implemented using the xcolor package and following the brand and
visual identity guidelines of the University of Piura.

