Name:           perl-Test-Object
Version:        0.08
Release:        1%{?dist}
Summary:        Thorough testing of objects via registered handlers
Summary(ru):    Полноценное тестирование объектов через зарегистрированные обработчики
License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/release/Test-Object
Source0:        https://cpan.metacpan.org/modules/by-module/Test/Test-Object-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

# RU: Инструменты сборки.
# EN: Build tooling.
BuildRequires:  perl
BuildRequires:  perl(ExtUtils::MakeMaker) >= 6.76

# RU: Зависимости модуля (используются при сборке и во время выполнения).
# EN: Module dependencies (used for both build and runtime).
BuildRequires:  perl(Carp)
BuildRequires:  perl(Exporter)
BuildRequires:  perl(Scalar::Util) >= 1.16
BuildRequires:  perl(strict)
BuildRequires:  perl(Test::More)
BuildRequires:  perl(vars)
BuildRequires:  perl(warnings)

# RU: Тестовый набор.
# EN: Test suite.
BuildRequires:  perl(File::Spec)
BuildRequires:  perl(File::Spec::Functions)
BuildRequires:  perl(FindBin)
BuildRequires:  perl(lib)
BuildRequires:  perl(Test::Builder::Tester)
BuildRequires:  perl(Test::Harness)

%description
Test::Object is a testing module that allows you to verify an object against
the expected behavior of all classes in its inheritance tree using a single
call and a set of registered handlers.

%description -l ru
Test::Object — модуль для тестирования Perl-объектов, который позволяет одним
вызовом проверить соответствие объекта ожидаемому поведению всех классов в его
дереве наследования. Тесты строятся на основе зарегистрированных обработчиков и
избавляют от необходимости писать однотипные проверки вручную.

%prep
%autosetup -n Test-Object-%{version}

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1

%make_build

%install
%make_install

%perl_process_packlist
%perl_gen_filelist

%{_fixperms} -c %{buildroot}

%check
%make_build test

%files -f %{name}.files
%license LICENSE
%doc Changes CONTRIBUTING README

%changelog
* Fri Jan 16 2026 NiceOS Team <niceos@ncsgp.ru> - 0.08-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
