# Overview

The Particle Accelerator Language Standard (PALS) defines a standard for the sharing of
machine information in general and lattice information in particular for
particle accelerators and storage rings. PALS aims to promote:

 - Portability between various applications and differing algorithms
 - A unified open access description for scientific data (publishing and archiving)
 - A unified description for post-processing, visualization and analysis.

Additionally, associated PALS code will be usable from within simulation programs to read and write
PALS files thus relieving programmers from reinventing the wheel.

PALS is able to describe the connections between various things
from the connection of injection and extraction lines to a storage ring to the interaction region
of colliding beam storage rings where particles are moving through magnets in opposite directions. A PALS
based lattice is able to
hold all the information about an entire machine complex from beam creation to dump lines enabling a 
single lattice to be used as the basis of start-to-end simulations.

PALS is built to be easily customizable so that custom information may be inserted by a program into a lattice.
This custom information is generally not usable by other programs but can be useful when a program accesses
PALS files that it generated. 


%---------------------------------------------------------------------------------------------------
## What PALS Is

PALS is a schema that defines things like the names of various lattice element kinds, 
how to organize lattice elements into lines which beams of particles or photons can move through, etc. 
PALS is also being developed to describe non-lattice things like the machine control system, power supply
connections, shielding wall geometries, etc.

%---------------------------------------------------------------------------------------------------
## What PALS Is Not

PALS does not do simulations and, in particular, does not do tracking. That said, a PALS file
can store parameters that can be used to configure simulations. 

%---------------------------------------------------------------------------------------------------
(s:std.components)=
## PALS components

The general idea as to how a simulation program could use PALS to read and write lattice
files and how input files can be generated from PALS files is shown schematically below.
```{figure} figures/translator.svg
:width: 70%
:name: f:trans

Schematic showing how a simulation program can interact with a PALS file and how program input files
can be generated from a PALS file.
```
The components here are:
- **Simulation program:** A simulation program.
- **Interface layer:** Code to interface between the structures defined by the program and the 
  lattice structure defined by the parser. This code will be program specific and outside the
  scope of the standard. However, structure conversion should (hopefully) be 
  relatively straightforward.
- **Parser:** Package supplied with PALS. A [parser](#s:parser.intro) reads and writes PALS files
  and puts information into an "expanded form".
  This includes expanding beam lines, evaluating expressions, etc.
- **Reader / Writer:** Package to read/write files in a common file format (YAML, JSON, TOML, etc.).
  Packages to do this are widely available.
- **PALS File:** A file conforming to the PALS schema, written in a file format such as YAML, JSON, TOML, etc.
- **Program Input File(s):** Input files written in the program's native lattice format.
- **Translator Layer:** A [translator](#s:translator.intro) that takes the information from a parsed
  PALS file and creates input files for the program. This code is specific to the program's
  input format, not to the program itself, so one translator can serve every program that reads that format.

A program can use PALS in one of two ways. It can link a parser directly, through an
interface layer that maps the parser's in-memory structures to the program's own.
Or a translator can write the program's native input files from the parsed lattice,
so the program itself needs no change.
The translator in the figure goes in one direction only, from PALS to the program's format.
Going the other way, from a program's native format to PALS, is generally done by the program itself,
since it can already read its own format (see [](#s:language.convert)).

PALS can be divided into several pieces:
- **PALS Schema:** The schema defines, in a language agnostic manner, the information that
can appear in a PALS file. This includes standardized names of lattice elements and 
lattice parameters, definitions of lattice parameters, how lattice elements can be organized
into branches to describe the entire accelerator complex, etc.
- **File formats:** PALS data consists of dictionaries, lists, strings, numbers, and booleans,
which YAML, JSON, TOML, and similar formats all represent natively.
Converting a PALS file between these formats is therefore generally straightforward.
Some values, however, are not supported in the same way by every format.
For example, the [special values](#s:specialvalues) `null` and `Inf` have no direct equivalent
in some formats, and PALS does not yet specify how to write them there
(see [Data Formats](#s:syntax)).

