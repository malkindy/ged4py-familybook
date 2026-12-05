# HIJRI Calendar Support Plan

**Project:** ged4py-familybook

**Version:** 1.0 (Draft)

**Status:** Planning

---

# 1. Purpose

## 1.1 Objective

The purpose of this project is to extend the open-source **ged4py** library with support for the Hijri (Islamic) calendar as defined by the GEDCOM 5.5.1 specification.

The implementation is primarily intended to support the requirements of the Family Book project, while remaining suitable for contribution back to the upstream ged4py project.

---

# 2. Background

During the evaluation of several GEDCOM parsing libraries, ged4py was selected as the preferred candidate because of its:

* clean object-oriented architecture
* strong Unicode support
* robust GEDCOM parsing
* automatic cross-reference resolution
* comprehensive automated test suite

However, testing identified one significant limitation.

GEDCOM dates using the Hijri calendar:

```
@#DHIJRI@
```

are currently rejected with an exception:

```
ValueError:
Unknown calendar
```

Investigation of the source code showed that the limitation is confined to the calendar subsystem.

The underlying dependency, **convertdate**, already provides Islamic calendar calculations, indicating that the missing functionality is an integration gap rather than a mathematical limitation.

---

# 3. Goals

This project aims to:

* support Hijri dates defined by GEDCOM 5.5.1
* preserve compatibility with existing functionality
* follow the existing architecture of ged4py
* avoid unnecessary modifications outside the calendar subsystem
* maintain a passing automated test suite throughout development

---

# 4. Scope

The project includes:

* adding the HIJRI calendar type
* implementing HijriDate
* supporting Hijri date parsing
* integrating Hijri chronological comparison
* extending the visitor interface
* adding automated unit tests

The project does not intend to modify unrelated parser functionality.

---

# 5. Development Strategy

Development will proceed in small, independently verifiable steps.

Each implementation step will:

* introduce one logical change
* preserve compatibility
* pass the complete automated test suite
* be committed separately to Git

---

# 6. Planned Milestones

## M01 — Project Preparation **(Completed)**

* establish the development environment;
* configure the Git repository;
* configure GitHub remotes;
* verify the upstream test suite;
* document the implementation plan.


---

## M02 — Calendar Foundation
    - HIJRI enum
    - month definitions

## M03 — Hijri Calendar Implementation
    - implement HijriDate
    - implement calendar calculations using convertdate.islamic

## M04 — Parser Integration
    - register Hijri parser
    - support CalendarDate.parse()

---

## M05 — Visitor Support

* extend CalendarDateVisitor

---

## M06 — Automated Tests

* extend existing calendar tests
* verify parsing
* verify ordering
* verify string formatting
* verify visitor support

---

## M07 — Real GEDCOM Validation

Validate the implementation using Family Book GEDCOM files containing Hijri dates.

---

## M08 — Upstream Contribution

Evaluate submission of the implementation to the upstream ged4py project.

---

# 7. Success Criteria

The project will be considered complete when:

* Hijri GEDCOM dates are parsed successfully.
* Existing functionality remains unchanged.
* All existing tests continue to pass.
* New Hijri tests pass.
* Family Book GEDCOM files import successfully without calendar-related failures.

---

# 8. Guiding Principles

The implementation should:

* preserve the original architecture
* remain easy to review
* minimise maintenance burden
* be suitable for upstream contribution
* favour clarity over cleverness
