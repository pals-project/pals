(s:language.convert)=
# Conversion between PALS format and other formats

A translator translates between PALS and another lattice format such as Bmad, MAD-X, or SciBmad.
Translators for these formats are in development.
It is envisaged that converting to PALS format will be handled by the individual programs
that implement non-PALS languages since these programs already have the ability to read in
a non-PALS format. A simple way to develop conversion from PALS to other formats 
can be done by extending the code of a PALS parser since the parser can provide modules that can
be useful.

%---------------------------------------------------------------------------------------------------
(s:bmad.convert)=
## Bmad Conversion

Converting between PALS and [Bmad](https://github.com/bmad-sim/bmad-ecosystem):

- Conversion from Bmad to PALS can be done using the `Tao` program which
  is a program in the Bmad ecosystem. Run `Tao` with a
  Bmad lattice and then a PALS YAML file can be created using the command:
  ```{code} yaml
    write pals <file-name>
  ```
  where `<file-name>` is the name of the yaml file. The default file name, if `<file-name>` 
  is not present, is `lat_1.pals.yaml`. 

  The Bmad to PALS conversion uses the following conventions:
  - Bmad extension information uses `Bmad` for an extension name and `Bmad_` for an extension prefix.
  - If the PALS lattice element kind does not correspond to the Bmad kind, in the PALS file 
    the Bmad kind is recorded in a `Bmad.Bmad_key` node.
  - Bmad `overlay` elements are translated to PALS ABSOLUTE `Controllers` and Bmad `group` elements
    are translated to PALS RELATIVE `Controllers`.
  - Bmad `alias`, `type` and `descrip` attributes are translated to PALS `MetaP.alias`, 
    `MetaP.label`, and `MetaP.description` nodes respectively.

- Conversion from PALS to Bmad is performed by the `pals_to_bmad` function.
  A Julia based version of this function is in the `PALSParserJ.jl` repository 
  and a Python based version is in the `PALSParserPy` repository.

  The PALS to Bmad conversion uses the following conventions:
  - PALS multipole coefficients are plain field derivatives while Bmad's `An` and `Bn` carry a
    factor of `1/n!` and are integrated over the element length, so the two differ by `L/n!`.
    Where a multipole is the element's own strength it becomes `K1`, `K2` or `K3` instead, which
    are normalized but not length integrated and so need neither factor.
  - A bend's `MagneticMultipoleP.Kn0` is the field the bend actually has, while its
    `BendP` parameters give the reference geometry. Bmad states the difference between the two as
    `DG`, so the reference is subtracted off.
  - A PALS aperture limit is a signed transverse position, whereas a Bmad limit is a distance
    from the axis, so the low-side limits change sign: PALS `x_min: -0.03` becomes
    `x1_limit = 0.03`.
  - A branch's `periodic` setting becomes Bmad's `geometry`, `closed` or `open`.
  - PALS `Constant` and `Variable` definitions become Bmad definitions written above the
    elements that use them, Bmad resolving a name against what the file has defined *above* the
    point of use rather than anywhere in the file.
  - ABSOLUTE `Controllers` become Bmad `overlay` elements and RELATIVE `Controllers` become
    Bmad `group` elements, the reverse of the Bmad to PALS direction above.

%---------------------------------------------------------------------------------------------------
(s:madx.convert)=
## MAD-X Conversion

Conversion between PALS and [MAD-X](https://mad.web.cern.ch/mad/):

- Direct conversion from MAD-X to PALS is not yet available but an indirect path is to
  convert from MAD-X to Bmad using the madx_to_bmad.py script in the Bmad ecosystem and
  then converting from [Bmad to PALS](#s:bmad.convert).

- Conversion from PALS to MAD-X is performed by the `pals_to_madx` function.
  A Julia based version of this function is in the `PALSParserJ.jl` repository 
  and a Python based version is in the `PALSParserPy` repository.

The conversion uses the following conventions:
  - MAD-X has no field-valued attribute, so a stated field is normalized by the reference
    rigidity. `beam->brho` is unsigned where the rigidity that normalizes a field is signed, so
    the converter defines its own `pals_brho` constant and divides by that.
  - MAD-X states the reference energy in GeV, RF voltage in MV, RF frequency in MHz and RF phase
    in turns, where PALS states them in eV, V, Hz and radians.
  - MAD-X builds a bend out of its bend angle and arc length. PALS states the same geometry with
    any two of a curvature, a length and the angle, so the missing pair is derived. Face angles
    are measured from the sector face, so a rectangular face angle picks up the part of the bend
    angle that the element's `ref_geometry` assigns to that face.
  - `BodyShiftP` becomes a `SELECT, FLAG=ERROR` and `EALIGN` pair, MAD-X carrying misalignments
    as errors applied to a used sequence rather than as element attributes.
  - `Controllers` become MAD-X variables and deferred (`:=`) assignments. A PALS controller owns
    its variables, so two controllers may each have a variable of the same name; a MAD-X variable
    is a name in the one namespace the whole file shares, so a name more than one controller
    claims is prefixed with the controller that owns it. A RELATIVE controller moves its slave by
    how far the controller has turned from its initial setting, which MAD-X has no notion of, so
    the assignment carries the value of the expression at those initial settings as a subtracted
    term.
  - MAD-X has no geometry attribute -- whether a branch closes on itself follows from how it is
    used -- so a branch's `periodic` setting is carried across as a comment.

%---------------------------------------------------------------------------------------------------
(s:scibmad.convert)=
## SciBmad Conversion

Conversion between PALS and [SciBmad](https://github.com/bmad-sim/SciBmad.jl):

- Conversion from SciBmad to PALS is experimental. Code is at: [https://github.com/bmad-sim/Beamlines.jl/pull/114](https://github.com/bmad-sim/Beamlines.jl/pull/114).

- Conversion from PALS to SciBmad is performed by the `pals_to_scibmad` function in `PALSParserJ.jl`.

%---------------------------------------------------------------------------------------------------
(s:cosy.convert)=
## COSY INFINITY Conversion

Conversion between PALS and [COSY INFINITY](https://cosyinfinity.org):

- Conversion from COSY INFINITY to PALS is not available.

- Conversion from PALS to COSY INFINITY is performed by the Python package
  [pals2cosy](https://github.com/evvaletov/pals2cosy) (`pip install pals2cosy`), which writes a
  COSYScript program that computes the transfer map of one lattice branch. Each release names the
  commit of the standard it targets and is tested against the `examples/` files at that commit.
  Some PALS features are not currently translated; they are listed in the
  [pals2cosy README](https://github.com/evvaletov/pals2cosy#unsupported-constructs).

  The PALS to COSY INFINITY conversion uses the following conventions:
  - PALS multipole coefficients are plain field derivatives while COSY INFINITY's multipole
    elements take the field at the pole tip of a bore of radius `r`, so the two differ by `r^N/N!`.
  - COSY INFINITY bends a negative angle through its `CB` command, which mirrors `x`, so the face
    angles of a negative bend change sign.
  - With fringe fields on, a bend's half-gap is chosen so that COSY INFINITY's default Enge field
    has the `edge1_int` and `edge2_int` of the PALS file; without fringe fields the bend has hard
    edges.
  - COSY INFINITY's `RF` element is a thin kick, so a cavity becomes a kick between two drifts of
    half its length. The phase is taken relative to the arrival of the reference particle.
  - COSY INFINITY's solenoid has soft edges, so its focusing is weaker than that of the hard-edged
    PALS solenoid by about the ratio of the fringe length to the solenoid length.
  - `load`, `include`, `set`, ABSOLUTE `Controllers` and superposition are reported as errors;
    misalignments, forks and electric multipoles are reported as warnings.
