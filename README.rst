ged4py - Family Book Edition
===========================

This repository contains a modified distribution of ged4py,
the GEDCOM parser for Python originally developed by Andy Salnikov.

The Family Book edition extends the original parser with
Hijri calendar support for genealogical applications.

Package Information
-------------------

* Python package: ged4py
* Version: 0.5.2+familybook.1
* Python requirement: 3.11 or later
* License: MIT
* Maintainer: Family Book Project

Installation
------------

Install from a local checkout::

    python -m pip install .

Development and Testing
-----------------------

Install the development dependencies::

    python -m pip install -e ".[dev]"

Run the automated tests::

    python -m pytest

Calendar Demonstration
----------------------

Inspect the birth and death dates of an individual
in a GEDCOM file::

    python tests/hijri_parser_demo.py example.ged '@I0001@'

Supply your own GEDCOM file and individual identifier.

Upstream Project
----------------

Original repository:

https://github.com/andy-z/ged4py

Original documentation:

https://ged4py.readthedocs.io/

The upstream documentation may not describe the extensions
introduced by the Family Book edition.

Distribution
------------

This edition is maintained independently of the upstream
ged4py distribution on PyPI.

Privacy
-------

Personal genealogy files are not included in this distribution.
Users must supply their own GEDCOM data.

Copyright and License
---------------------

The original authorship, contributor acknowledgements and
MIT license are preserved.

See LICENSE and AUTHORS.rst for details.

Known Development Tooling Limitation
------------------------------------

All 73 functional tests pass, including the Hijri calendar tests.

Ruff linting and formatting checks pass.

Mypy 2.4.1 reports two typing errors in
``ged4py/detail/io.py`` related to the ``BufferedReader``
constructor.

These errors were independently reproduced against the
unmodified upstream revision ``3cfbb69``.

The original upstream implementation is intentionally
preserved. No functional failure has been demonstrated
as a result of these typing errors.

The Mypy verification workflow remains enabled.
