%global tl_name cweb-old
%global tl_revision 49271

Name:		texlive-%{tl_name}
Version:	%{tl_revision}
Release:	2
Summary:	TeX Live package cweb-old
Group:		Publishing
URL:		https://tug.org/texlive/
License:	LPPL
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/cweb-old.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
TeX Live package cweb-old.

