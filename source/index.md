# PALS: Particle Accelerator Language Standard

The **Particle Accelerator Language Standard (PALS)** defines a common, language-neutral
way to describe the lattices and machine information of particle accelerators and storage
rings — so that this information can be shared freely between simulation programs,
published, archived, and analyzed with a single, unified description.

A PALS-based lattice can hold the information for an entire machine complex, from beam
creation through to the dump lines, enabling start-to-end simulations built on a single
lattice. PALS itself does not perform simulations or tracking; it is the standardized
*description* that simulation programs read from and write to.

This documentation describes version {{ pals_version }} of PALS. The version rules are given in
section [](#s:palsroot).

```{admonition} Why PALS?
:class: tip

- **Portability** between applications and differing algorithms
- **Open access** description of scientific data for publishing and archiving
- **A unified basis** for post-processing, visualization, and analysis
```

## Explore the standard

::::{grid} 1 1 2 2
:gutter: 3

:::{grid-item-card} 🚀 Overview
:link: overview
:link-type: doc

What PALS is, what it is not, and how simulation programs interact with a PALS file.
:::

:::{grid-item-card} 📐 Top Level Structure
:link: top-level
:link-type: doc

This section introduces the PALS root object, the `facility` and `post_expansion` lists, and combining files with `include` and `load`.
:::

:::{grid-item-card} 🧩 Lattice Elements
:link: lattice-elements
:link-type: doc

The standardized element kinds, their parameters, and how they are grouped.
:::

:::{grid-item-card} 🔗 Beamlines & Construction
:link: beamlines
:link-type: doc

Organizing elements into lines and branches to describe an entire machine complex.
:::

:::{grid-item-card} 💻 Software Ecosystem
:link: tools
:link-type: doc

Parsers, visualization tools, and language converters for working with PALS files.
:::

:::{grid-item-card} 🤝 Contributing
:link: contributing
:link-type: doc

Governance, how to contribute, and guidelines for writing documentation.
:::

::::

```{toctree}
:maxdepth: 2
:hidden:
:caption: Overview

overview.md
definitions.md
```

```{toctree}
:maxdepth: 2
:hidden:
:caption: Schema

notation.md
top-level.md
species.md
names.md
parameter-values-and-controllers.md
coordinates.md
lattice-parameters.md
lattice-elements.md
lattice-element-kinds.md
lattice-element-parameters.md
lattice-element-parameter-groups.md
beamlines.md
lattice-construction.md
multipass.md
```

```{toctree}
:maxdepth: 2
:hidden:
:caption: Physics

bend-multipoles.md
dispersion.md
```

```{toctree}
:maxdepth: 2
:hidden:
:caption: Software Ecosystem

converters.md
tools.md
language-formats.md
```

```{toctree}
:maxdepth: 2
:hidden:
:caption: Extensions

extensions.md
```

```{toctree}
:maxdepth: 2
:hidden:
:caption: Back Matter

governance.md
contributing.md
how-to-write-docs.md
logos.md
```

