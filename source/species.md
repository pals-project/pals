(c:species)=
# Particle Species 

%---------------------------------------------------------------------------------------------------
(s:species.version)=
## Version

**Particle Species Naming, version 1.0**

The species names in this chapter are versioned separately from the rest of PALS, so that other
standards, such as [openPMD](https://github.com/openPMD/openPMD-standard), can refer to a fixed
version of them. Each version is tagged in the PALS repository as `species-vMAJOR.MINOR`, for
example `species-v1.0`. A reference to this chapter from outside PALS **should** name the version
or the tag.

A version number has the form `MAJOR.MINOR`. The rules for changing it are:

- A change that only adds to this chapter, such as a new particle name or a new notation, raises
  `MINOR`. Every name that was valid in the earlier version **must** still be valid and **must**
  still name the same species.
- A change that removes a name, makes a valid name invalid, or changes which species a name
  refers to raises `MAJOR` and resets `MINOR` to zero.
- A change to wording that leaves every name and its meaning as it was does not change the version.

These rules apply to this chapter only. The rest of PALS is not bound by them.

Changes:

- 1.0: First version.

%---------------------------------------------------------------------------------------------------
## Elementary Particles

Namings for fundamental fermions and their anti-matter particles.

Quarks:

- `"up"`, `"anti-up"`
- `"down"`, `"anti-down"`
- `"charm"`, `"anti-charm"`
- `"strange"`, `"anti-strange"`
- `"top"`, `"anti-top"`
- `"bottom"`, `"anti-bottom"`

Leptons:

- `"electron"`, `"positron"`
- `"electron-neutrino"`, `"anti-electron-neutrino"`
- `"muon"`, `"anti-muon"`
- `"muon-neutrino"`, `"anti-muon-neutrino"`
- `"tau"`, `"anti-tau"`
- `"tau-neutrino"`, `"anti-tau-neutrino"`

Gauge & Higgs Bosons:

- `"photon"`
- `"gluon"`
- `"w-plus-boson"`
- `"w-minus-boson"`
- `"z-boson"`
- `"higgs"`

## Hadrons and Jets

Names are:
- `"proton"`, `"anti-proton"`
- `"neutron"`, `"anti-neutron"`
- `"pion+"`, `"pion-"`, `"pion0"`
- `"deuteron"`, `"anti-deuteron"`
- `"triton"`, `"anti-triton"`
- `"helion"`, `"anti-helion"`

A `"deuteron"`, `"triton"` or `"helion"` is the nucleus of `"#2H"`, `"#3H"` or `"#3He"`.

A particle species not named in this document is written as `pdg:` followed by
its number in the [Monte Carlo particle numbering scheme][pdg-numbering] of the
Particle Data Group (PDG). An antiparticle has the negative of its particle's
number. Examples:

- `"pdg:321"` for a positive kaon, and `"pdg:-321"` for a negative kaon
- `"pdg:3122"` for a lambda baryon
- `"pdg:3222"` for a positive sigma baryon

Geant4, PYTHIA, HepMC and other Monte Carlo codes use the same numbers.

A species that this document names **should** be written by that name, not by
its PDG number: `"proton"`, not `"pdg:2212"`.

[pdg-numbering]: https://pdg.lbl.gov/2026/reviews/rpp2026-rev-monte-carlo-numbering.pdf

## Atoms & Isotopes

Valid element names are the symbols of the periodic table, defined
by *The International Union of Pure and Applied Chemistry* (IUPAC).
An example would be `"Si"` for silicon.

The names are case sensitive.

Specifications of isotopes are denoted by a pound symbol `#` followed
by the isotopic number followed by an element, e.g.: `"#3He"` for
Helium-3.

An anti-atom is written with `anti-` in front of the atom, e.g. `"anti-H"` for
antihydrogen and `"anti-#4He"` for anti-helium-4.

## Molecules

A molecule is written as its chemical formula: a sequence of atoms (elements
or isotopes, as above), each followed by the number of that atom in the
molecule. A count of one is left out. A group of atoms can be put in
parentheses `( )` or square brackets `[ ]`, followed by a count for the whole
group. The two mean the same, and groups can be nested.

Examples:

- `"H2"` for molecular hydrogen
- `"H2O"` for water
- `"#2H2O"` for heavy water (two deuterium atoms and one oxygen atom)
- `"CH3COOH"` for acetic acid
- `"Ca(OH)2"` for calcium hydroxide
- `"K4[Fe(CN)6]"` for potassium ferrocyanide

As for atoms, the names are case sensitive: `"CO"` is carbon monoxide and `"Co"`
is cobalt. A single atom with no count, such as `"He"` or `"#3He"`, is an atom and
not a molecule.

Only the number of each kind of atom matters. An atom that appears more than
once is counted each time, so `"CH3COOH"` and `"C2H4O2"` name the same species.
Isomers, which have the same atoms arranged differently, are not distinguished.

## Charge State

The charge of an atom or molecule is written after it as `+` or `-` followed
by the size of the charge in units of the elementary charge. For a charge of
one, the number can be left out, so `"Cl-"` and `"Cl-1"` are the same. For a
charge of up to three, the sign can be repeated instead, so `"He++"` and `"He+2"`
are the same. An atom or molecule written without a charge is neutral.

Examples:
- `"He++"` or `"He+2"` for a doubly charged `He` ion
- `"Cl-"` or `"Cl-1"` for a singly charged `Cl` ion
- `"H+"` for a hydrogen ion
- `"#3He+2"` or `"#3He++"` for a fully ionized helium-3 atom
- `"Au+79"` for a fully ionized gold atom
- `"SO4-2"` for a sulfate ion
- `"anti-#4He-2"` for a fully ionized anti-helium-4 atom
