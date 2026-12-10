%---------------------------------------------------------------------------------------------------
(s:field.params)=
## FieldP: Electromagnetic Field Parameters

The `FieldP` parameter group describes the electromagnetic field of a lattice element in cases
where the longitudinally uniform, hard edge fields of the
[`MagneticMultipoleP`](#s:mag.mult.params), [`ElectricMultipoleP`](#s:elec.mult.params),
[`SolenoidP`](#s:solenoid.params), and [`RFP`](#s:rf.params) parameter groups are not sufficient.
Typical cases are a magnet whose measured three dimensional field has been tabulated on a grid,
and an element where the variation of the field along the longitudinal direction must be
represented.

`FieldP` has a single component, `fields`, whose value is a list of **field sources**:
```{code} yaml
FieldP:
  fields:
    - field:
        ...             # Components of the first field source.
    - field:
        ...             # Components of the second field source.
```
A list is used since an element may have more than one field source and since a given
[parameter group may only appear once](#s:param.groups) in an element.
Examples where multiple sources are needed are an RF cavity represented by several modes and a
magnet represented by a measured field along with a separately powered correction coil.

%---------------------------------------------------------------------------------------------------
(s:field.common)=
### Components Common to all Field Sources

Independent of the setting of `representation`, every `field` in the `fields` list has the
following components:
```{code} yaml
representation: null                  # [enum] How the field is represented. Must be set.
anchor: CENTER                        # [enum] Element point the field is positioned with respect to.
r_origin: [0, 0, 0]                   # [m] Vector from the anchor point to the field origin.
field_geometry: FOLLOWS_REF_GEOMETRY  # [enum] Coordinates the field is expressed in.
BodyShiftP: null                      # [struct] Orientation of the field source.
field_scale: 1                        # [-] Scale factor applied to the field.
master_parameter: null                # [string] Element parameter that scales the field.
master_value: null                    # [real] Value of `master_parameter` the field corresponds to.
harmonic: 0                           # [int] Harmonic of the RF frequency. Zero for a static field.
phase: 0                              # [rad] Phase offset of an oscillating field.
is_on: true                           # [logical] Turns this field source on or off.
```
%
- **representation**

  The `representation` component selects how a given source is represented. The possible settings are:
  ```{code} yaml
  GRID                # Field tabulated on a grid of points.
  MULTIPOLE_PROFILE   # Longitudinal profile applied to the multipole parameters of the element.
  ```

  ```{note}
  Additional settings of `representation` are expected to be added to the standard.
  See the [Field Representations Not Yet in the Standard](#s:field.future) section.
  ```
%
- **anchor**

  The `anchor` component selects the point of the element that the field source is positioned
with respect to. Possible settings are:
  ```{code} yaml
  ENTRANCE          # Origin of the entrance coordinate frame.
  CENTER            # Default. Center of the element on the reference curve.
  EXIT              # Origin of the exit coordinate frame.
  ```
The entrance and exit coordinate frames are discussed in the
[Element Entrance and Exit Coordinates](#s:ent.exi) section. All three points lie on the
{math}`x = y = 0` curve of the element body coordinates.
%
- **r_origin**

  The `r_origin` component is the vector from the `anchor` point to the origin of the field
source, expressed in [element body coordinates](#s:coords).
Like all position vectors in PALS, `r_origin` is Cartesian. This is true even when the field
itself is expressed in a non-Cartesian geometry.
%
- **field_geometry**

  The `field_geometry` component selects the coordinate system that the field of the source is
expressed in. The possible settings are the same as for the
[`multipole_geometry`](#s:bend.params) component of `BendP`:
  ```{code} yaml
  FOLLOWS_REF_GEOMETRY  # Default. Use geometry equivalent to the setting of `ref_geometry`.
  VERTICALLY_PURE       # Vertically pure multipoles with arc geometry.
  HORIZONTALLY_PURE     # Horizontally pure multipoles with arc geometry.
  CHORD                 # Z-axis along the chord connecting the entrance origin point to the exit origin point.
  ENTRANCE_COORDS       # Rectangular coordinates commensurate with the entrance coordinates.
  EXIT_COORDS           # Rectangular coordinates commensurate with the exit coordinates.
  ```
For an element whose reference curve is a straight line, all settings are equivalent and
`field_geometry` may be ignored. For a [`Bend`](#s:bend) with `ref_geometry` set to `ARC`, a
setting of `FOLLOWS_REF_GEOMETRY` means that the longitudinal axis of the field source follows
the reference arc. This differs from `multipole_geometry`, for which `FOLLOWS_REF_GEOMETRY` in such
a bend is equivalent to `VERTICALLY_PURE`.

  With the `CHORD`, `ENTRANCE_COORDS`, and `EXIT_COORDS` settings, the longitudinal axis of the
field source is the straight line through the origin of the field source, that is through the
point located by `anchor` and `r_origin`, in the direction of the chord, of the {math}`z` axis of
the entrance coordinates, or of the {math}`z` axis of the exit coordinates respectively. For
example, with `CHORD` the axis is the chord itself when `anchor` is `ENTRANCE` or `EXIT` and
`r_origin` is zero, and is parallel to the chord and displaced from it by the sagitta when
`anchor` is `CENTER` and `r_origin` is zero.

  The `VERTICALLY_PURE` and `HORIZONTALLY_PURE` settings characterize a multipole expansion and
are not applicable to a field tabulated on a grid. It is an error to use either setting with
`representation` set to `GRID`.
%
- **BodyShiftP**

  A field source may be given a [`BodyShiftP`](#s:bodyshift.params) parameter group to orient the
source with respect to its nominal position. The components have the same meaning as when
`BodyShiftP` is applied to an element except that the shift is measured with respect to the
origin of the field source, that is with respect to the point located by `anchor` and `r_origin`,
and not with respect to the center of the element.

  A `BodyShiftP` group applied to the element as a whole moves the element body and hence moves
all of the element's field sources along with it. A `BodyShiftP` group applied to a field source
moves that source alone and can be used to represent, for example, a coil that is misaligned
within its yoke.
%
- **field_scale**

  The `field_scale` component is a dimensionless factor that multiplies the field of the source.
%
- **master_parameter**, **master_value**

  The `master_parameter` component names the element parameter that sets the strength of the field
source. The `master_value` component gives the value of that parameter which corresponds to the
field as tabulated or as given by the expansion coefficients. The field of the source is scaled by
the ratio of the two:
  ```{math}
  :label: fieldmaster
  \text{field} = \text{field\_scale} \cdot
    \frac{\text{value of master\_parameter}}{\text{master\_value}} \cdot \text{tabulated field}
  ```
With `master_parameter` set, a simulation program that changes the value of the named parameter
will scale the field of the source accordingly. This makes it possible to vary the strength of a
magnet that is represented by a measured field without modifying the field data.

  If `master_parameter` is set, `master_value` must be set as well and must be nonzero.
If `master_parameter` is not set, the field of the source is `field_scale` times the tabulated
field and is independent of the element's other parameters.

  Setting `master_parameter` scales the field of the source and nothing else. It does not change
what the element's other parameter groups contribute. See the
[Field Superposition](#s:field.superposition) section.
%
- **harmonic**, **phase**

  A `harmonic` of zero, the default, signifies a static field. A nonzero `harmonic` signifies a
field oscillating at `harmonic` times the [`RFP`](#s:rf.params) `frequency` of the element.
With {math}`n` being the value of `harmonic`, the field at time {math}`t` is
  ```{math}
  :label: fieldosc
  {\bf F}({\bf r}, t) = \text{Re} \left[ \widehat{\bf F}({\bf r}) \,
    e^{i (2 \pi \, n \, f \, t \, + \, \text{phase} \, + \, \text{phase}_{RF})} \right]
  ```
where {math}`\widehat{\bf F}` is the complex field of the source, {math}`f` is the `RFP`
`frequency`, and {math}`\text{phase}_{RF}` is the RF phase of the element as defined in the
[`RFP`](#s:rf.params) section. The `phase` component of the field source is thus an offset
added to the phase of the element as a whole, so that the relative phase of several sources of
one cavity is preserved when the cavity phase is changed.

  A nonzero `harmonic` requires the element to have an `RFP` parameter group with the RF
frequency set. It is an error if this is not the case.
With `harmonic` set to zero, the field of the source must be real.
%
- **is_on**

  The `is_on` component turns the individual field source on or off. When off, the source
contributes no field. This is independent of the element's own
[`is_on`](#s:non.params) parameter, which turns off all of the fields of the element.

%---------------------------------------------------------------------------------------------------
(s:field.superposition)=
### Field Superposition

The total field of an element at a given point and time is the sum of:

1. The fields of all entries in the `FieldP` `fields` list whose `is_on` is `true`, and
2. The fields given by the element's other parameter groups, that is by
   [`MagneticMultipoleP`](#s:mag.mult.params), [`ElectricMultipoleP`](#s:elec.mult.params),
   [`SolenoidP`](#s:solenoid.params), and [`RFP`](#s:rf.params).

Except for a `MULTIPOLE_PROFILE` source, described below, a field source never removes a field
that the element's other parameter groups give. In
particular, a parameter named by the `master_parameter` component of a field source scales that
source as in Eq. [](#fieldmaster) and otherwise contributes exactly as it would if the source
were not present. Whether the field of a parameter that is also represented by a field source
should be counted is a question for the lattice designer, who answers it by what is put in the
file, in the same way as for the normalized and length integrated multipole components of
[`MagneticMultipoleP`](#s:mag.mult.params).

A [`MULTIPOLE_PROFILE`](#s:field.profile) source has no field of its own. It instead modulates
the field of the parameters it applies to: the field of each such parameter is the
longitudinally uniform, hard edge field of the second item above multiplied by the profile
function {math}`g(z)` of the source. A parameter that a `MULTIPOLE_PROFILE` source applies to
therefore contributes {math}`g(z)` times its hard edge field in place of, and not in addition to,
that field. This is a property of what the representation means and
not a choice about superposition. Counting such a parameter twice would give
{math}`1 + g(z)` times its field, which is not a field that any element has.

If the element's `is_on` parameter is `false`, all of the fields of the element are zero
irrespective of the settings of the individual field sources.

Elements may overlap longitudinally, either through a [`UnionEle`](#s:unionele) element or
through the [`placement`](#s:placement) or [`superposition`](#s:superposition) constructs.
Where elements overlap, the total field is the sum of the fields of the overlapping elements.

%---------------------------------------------------------------------------------------------------
(s:field.grid)=
### GRID: Field Tabulated on a Grid

With `representation` set to `GRID`, the field is given by its values at the points of a
regularly spaced grid. The recommended way to supply the data is to reference an external
[openPMD](https://github.com/openPMD/openPMD-standard) file:
```{code} yaml
FieldP:
  fields:
    - field:
        representation: GRID
        file: "q01w-field.h5"           # [string] File holding the field data.
        path: "/ExternalFieldMesh/01/"  # [string] Path to the field group within the file.
```
The `file` component names a file holding an external field mesh group as defined by the
openPMD [BeamPhysics extension](#s:field.openpmd). The `path` component gives the path of the
group within that file. As with [included files](#s:includefiles), a relative `file` path is
interpreted relative to the location of the file that contains the `file` component.

Field data is kept in a separate file, and not in the PALS file itself, since the data for a
single magnet is commonly many megabytes in size. Keeping the data external also means that a
field shared by many elements is stored once.

Alternatively, and primarily for small grids such as those used in examples and in test suites,
the data may be given inline:
```{code} yaml
    - field:
        representation: GRID
        grid_geometry: RECTANGULAR      # [enum] Geometry of the grid.
        grid_size: [3, 3, 11]           # [int] Number of points along each axis.
        grid_lower_bound: [1, 1, 1]     # [int] Index of the first point along each axis.
        grid_spacing: [0.01, 0.01, 0.05]  # [m] Spacing between grid points.
        axis_labels: [x, y, z]          # [list] Names of the grid axes.
        magnetic_field: ...             # [list] [T] Field at the grid points.
        electric_field: ...             # [list] [V/m] Field at the grid points.
```
%
- **grid_geometry**

  Possible settings are:
  ```{code} yaml
  RECTANGULAR       # Default. Field given as a function of (x, y, z).
  CYLINDRICAL       # Field given as a function of (r, theta, z).
  ```
With `CYLINDRICAL`, the components of `grid_spacing` have units of `[m]`, `[rad]`, and `[m]`.
A `grid_size` of one in the `theta` direction signifies a field that is independent of `theta`.
%
- **axis_labels**

  The `axis_labels` component gives the names of the grid axes ordered from the outermost to the
innermost index of the `magnetic_field` and `electric_field` data. The default is `[x, y, z]` for
`RECTANGULAR` geometry and `[r, theta, z]` for `CYLINDRICAL` geometry.
%
- **magnetic_field**, **electric_field**

  These components give the field at the grid points. The data is nested lists, with the
outermost list running over the first axis of `axis_labels` and the innermost entry being the
three field components at a point. The components are
{math}`(B_x, B_y, B_z)` or {math}`(B_r, B_\theta, B_z)` for `magnetic_field`, and
{math}`(E_x, E_y, E_z)` or {math}`(E_r, E_\theta, E_z)` for `electric_field`, according to the
setting of `grid_geometry`. A component that is not present is zero everywhere.
Where `harmonic` is nonzero, each field component is a two element list `[re, im]` giving the
real and imaginary parts of the complex field of Eq. [](#fieldosc).

The field components of a grid are expressed in the coordinate system of the grid itself, that is
in {math}`(x, y, z)` for `RECTANGULAR` geometry and in {math}`(r, \theta, z)` for `CYLINDRICAL`
geometry. That coordinate system is positioned by `anchor`, `r_origin`, and any `BodyShiftP`
group of the source, and its longitudinal axis is set by `field_geometry`.

The values on the grid are the field at the grid points and are not averages over a cell.
How the field is evaluated away from the grid points is not part of this standard. Interpolation
is an algorithmic choice and a program specific setting for it belongs in
[`TrackingP`](#s:tracking.params).

%---------------------------------------------------------------------------------------------------
(s:field.profile)=
### MULTIPOLE_PROFILE: Longitudinal Profile of the Multipole Parameters

With `representation` set to `MULTIPOLE_PROFILE`, the source has no field of its own. Instead the
field of the element's multipole and solenoid parameters that the source applies to is multiplied
by a **profile function** {math}`g(z)` of the longitudinal position. This is the least expensive
way to represent an element whose field is not longitudinally uniform and it is the natural way
to represent the field at the ends of an element, that is the "fringe field".

Writing {math}`{\bf F}_{hard}` for the longitudinally uniform, hard edge field of the parameters
that the source applies to, the field that those parameters give in the presence of the source is
```{math}
:label: fieldprofile
{\bf F}(x, y, z) = g(z) \, {\bf F}_{hard}(x, y)
```
The components of a `MULTIPOLE_PROFILE` source, in addition to the
[components common to all field sources](#s:field.common), are:
```{code} yaml
profile: null         # [enum] Profile function. Must be set.
applies_to: null      # [list] Element parameters the profile applies to. Null means all of them.
entrance: null        # [struct] Profile at the entrance end.
exit: null            # [struct] Profile at the exit end.
z: null               # [m] Longitudinal positions. Used with `profile` set to `TABLE`.
g: null               # [-] Profile values. Used with `profile` set to `TABLE`.
```

```{note}
Eq. [](#fieldprofile) does not satisfy Maxwell's equations. A multipole coefficient that varies
with {math}`z` implies longitudinal field components that Eq. [](#fieldprofile) does not include.
A `MULTIPOLE_PROFILE` source therefore specifies the longitudinal variation of the transverse
multipole coefficients only, and a simulation program may add the longitudinal components that
Maxwell's equations imply. The same is true of a profile applied to the `Bsol` component of
[`SolenoidP`](#s:solenoid.params): a longitudinal field that varies with {math}`z` implies a radial
field, to lowest order {math}`B_r = -\frac{r}{2} \, g'(z) \, B_{sol}`, that
Eq. [](#fieldprofile) does not include. Where the neglected components matter, use the
[`GENERALIZED_GRADIENT`](#s:field.future) representation instead.
```

Since a `MULTIPOLE_PROFILE` source has no field of its own, only some of the
[components common to all field sources](#s:field.common) apply to it:
- `anchor` sets the point from which {math}`z` is measured. Since the profile depends on the
longitudinal position only, {math}`z` is measured along the reference curve of the element body
coordinates, starting at the `anchor` point. The profile is moved longitudinally with the
`z_edge` values of the `entrance` and `exit` components.
- `is_on` turns the profile on and off. With `is_on` set to `false` the parameters the source
applies to give their hard edge field.

The other common components, that is `r_origin`, `field_geometry`, `BodyShiftP`, `field_scale`,
`master_parameter`, `master_value`, `harmonic`, and `phase`, do not apply and must be left at
their default values. In particular, `r_origin` is a Cartesian vector and so cannot follow a
curved reference curve, there is no field of the source to scale with `field_scale` or
`master_parameter`, and the profile is static. See the
[Field Superposition](#s:field.superposition) section.
%
- **applies_to**

  The `applies_to` component is a list of the element parameters that the profile applies to,
named as in the [`master_parameter`](#s:field.common) component. Example:
  ```{code} yaml
  applies_to: [MagneticMultipoleP.Kn1, SolenoidP.Bsol]
  ```
A parameter in `applies_to` stands for the field component it describes and not for the
particular form in which that component is set. For example, `MagneticMultipoleP.Kn1`,
`MagneticMultipoleP.Bn1`, `MagneticMultipoleP.Kn1L`, and `MagneticMultipoleP.Bn1L` all name the
normal quadrupole component, and any of them applies the profile to that component whichever form
is set in the element.
The default, `null`, means that the profile applies to all of the field parameters of the
element, that is to all components of the element's
[`MagneticMultipoleP`](#s:mag.mult.params), [`ElectricMultipoleP`](#s:elec.mult.params), and
[`SolenoidP`](#s:solenoid.params) groups.

  An element may have more than one `MULTIPOLE_PROFILE` source so that different multipole orders
can be given different profiles. This is commonly needed since the multipole components of a
magnet do not all fall off over the same distance. It is an error for two sources to apply to the
same field component.

  A [`Bend`](#s:bend) describes the fringe field of its dipole component with the
[`edge1_int`](#s:bend.params) and `edge2_int` components of `BendP`. Where a `MULTIPOLE_PROFILE`
source applies to the dipole component, that is to `MagneticMultipoleP.Kn0` or one of its
equivalent forms, the profile describes the same fringe field. The values of `edge1_int` and
`edge2_int` then follow from the profile through the integral that defines them, and it is an
error for a value given in the lattice file to be inconsistent with the profile.
%
- **profile**

  The `profile` component selects the profile function. Possible settings are:
  ```{code} yaml
  HARD_EDGE   # Unity between the entrance and exit edges and zero outside.
  ENGE        # Enge function at each end.
  TANH        # Hyperbolic tangent at each end.
  POLYNOMIAL  # Polynomial in z at each end.
  TABLE       # Tabulated as a function of z.
  ```

  With the `ENGE`, `TANH`, and `POLYNOMIAL` settings, the profile is the product of a function
that rises at the entrance end and a function that falls at the exit end:
  ```{math}
  :label: fieldprofends
  g(z) = g_{ent}(z - z_{ent}) \cdot g_{exit}(z_{exit} - z)
  ```
where {math}`z_{ent}` and {math}`z_{exit}` are the longitudinal positions of the entrance and exit
edges of the field, measured from the `anchor` point, and each of the two functions
goes to unity for a large positive argument and to zero for a large negative argument.
The `entrance` and `exit` components give the parameters of the two functions:
  ```{code} yaml
  entrance:
    z_edge: 0       # [m] Position of the entrance edge from the anchor point.
    C: [0, 8.3]     # Coefficients of the entrance function.
  exit:
    z_edge: 0.6     # [m] Position of the exit edge from the anchor point.
    C: [0, 8.3]     # Coefficients of the exit function.
  ```
For the `POLYNOMIAL` setting, `entrance` and `exit` have in addition a `C_len` component, described
below. The `z_edge` component is the position of the step for `HARD_EDGE`, the point where
{math}`g_{end} = 1/2` for `TANH` and for `ENGE` with {math}`C_0 = 0`, and the center of the
transition region for `POLYNOMIAL`. The `HARD_EDGE` setting uses `z_edge`
only. With the default `z_edge` values, the longitudinal positions of the element's entrance and
exit faces, `HARD_EDGE` gives the same field as an element without a `MULTIPOLE_PROFILE` source.
If `entrance` or `exit` is not given, the corresponding end is hard edged with the step at the
default `z_edge` position.
%
- **ENGE profile**

  With `profile` set to `ENGE`, the function at an end is
  ```{math}
  :label: fieldenge
  g_{end}(s) = \frac{1}{1 + \exp[P(-s)]}, \qquad
  P(s) = C_0 + C_1 \, s + C_2 \, s^2 + \ldots
  ```
with the {math}`C_n` given by the `C` component. This is the same Enge function that is used to
characterize the fringe field of a [`Bend`](#s:bend.params), and in the case where all
coefficients except {math}`C_0` and {math}`C_1` are zero, {math}`C_1` is related to the
[`edge1_int`](#s:bend.params) and `edge2_int` field integrals of `BendP` by
  ```{math}
  C_1 = \frac{1}{2 \cdot \text{edge\_int}}
  ```
The {math}`C_0` coefficient shifts the effective position of the edge and is therefore redundant
with `z_edge`. The units of {math}`C_n` are `[1/m^n]`.
%
- **TANH profile**

  With `profile` set to `TANH`, the function at an end is
  ```{math}
  :label: fieldtanh
  g_{end}(s) = \frac{1}{2} \left[ 1 + \tanh \! \left( \frac{s}{C_0} \right) \right]
  ```
where {math}`C_0`, in units of `[m]`, is the distance over which the field rises and is given as
the single coefficient of the `C` component.
%
- **POLYNOMIAL profile**

  With `profile` set to `POLYNOMIAL`, the function at an end is
  ```{math}
  :label: fieldpoly
  g_{end}(s) = \begin{cases}
    0 & s < -C_{len}/2 \\
    C_0 + C_1 \, s + C_2 \, s^2 + \ldots & -C_{len}/2 \le s \le C_{len}/2 \\
    1 & s > C_{len}/2
  \end{cases}
  ```
where the length {math}`C_{len}` of the transition region is given by the `C_len` component of
the `entrance` and `exit` structures. The transition region is centered on `z_edge`, as for the
other settings. The coefficients are not checked for
continuity at the ends of the transition region. A polynomial profile is used where the field
is to be represented over a finite interval with a series whose derivatives are all finite,
which is a requirement of some tracking algorithms.
%
- **TABLE profile**

  With `profile` set to `TABLE`, the profile is given by the `z` and `g` components, which are
lists of equal length giving the profile value at a set of longitudinal positions measured from
the `anchor` point. The positions must be in increasing order and need not be equally
spaced. The profile is zero outside the range of `z`. The `entrance` and `exit` components are not
used. How the profile is evaluated between the tabulated positions is not part of this standard.

Example of a quadrupole with an Enge fringe at both ends:
```{code} yaml
q01w:
  kind: Quadrupole
  length: 0.6
  MagneticMultipoleP:
    Kn1: 0.37
  FieldP:
    fields:
      - field:
          representation: MULTIPOLE_PROFILE
          profile: ENGE
          anchor: ENTRANCE
          entrance:
            z_edge: 0
            C: [0, 8.3]
          exit:
            z_edge: 0.6
            C: [0, 8.3]
```
Here the field of the quadrupole rises over roughly `1/8.3` meters at each end and the hard edge
field of `Kn1` is not used. Since the `anchor` is `ENTRANCE`, the `z_edge` values are measured
from the entrance face of the element.

%---------------------------------------------------------------------------------------------------
(s:field.openpmd)=
### Correspondence with the openPMD BeamPhysics Extension

External field meshes are also described by the
[BeamPhysics extension](https://github.com/openPMD/openPMD-standard/blob/upcoming-2.0.0/EXT_BeamPhysics.md)
of the openPMD standard. A PALS `GRID` field source and an openPMD external field mesh group
describe the same thing and the components correspond as follows:

```{list-table} Correspondence between PALS and openPMD field mesh components
:width: 100%
:header-rows: 1

* - PALS
  - openPMD
  - Notes
* - `anchor`
  - `eleAnchorPt`
  - `ENTRANCE`, `CENTER`, `EXIT` correspond to `beginning`, `center`, `end`.
* - `r_origin`
  - `gridOriginOffset`
  - Cartesian in both standards.
* - `field_geometry`
  - `gridCurvatureRadius`
  - Not equivalent. See point 2 below.
* - `field_scale`
  - `fieldScale`
  - Dimensionless in both standards.
* - `harmonic`
  - `harmonic`
  - Zero signifies a static field in both standards.
* - `phase`
  - `RFphase`
  - Different units and sign convention. See point 3 below.
* - `grid_geometry`
  - `gridGeometry`
  - `RECTANGULAR` and `CYLINDRICAL` correspond to `rectangular` and `cylindrical`.
* - `grid_size`
  - `gridSize`
  - Direct correspondence.
* - `grid_lower_bound`
  - `gridLowerBound`
  - Direct correspondence.
* - `grid_spacing`
  - `gridSpacing`
  - Direct correspondence.
* - `axis_labels`
  - `axisLabels`
  - openPMD orders the labels according to the data order of the file.
* - `magnetic_field`
  - `magneticField`
  - Complex valued in both standards.
* - `electric_field`
  - `electricField`
  - Complex valued in both standards.
* - `master_parameter`, `master_value`
  - None
  - No openPMD equivalent.
```

The openPMD extension leaves several points open that PALS must settle in order for field data to
be exchanged unambiguously:

1. **Units.** The openPMD extension does not give units for the field values, the grid spacing, or
   the frequency. PALS uses the units of the [Units](#s:units) section throughout, that is Tesla,
   Volts/m, meters, and Hz. Field data in an openPMD file is expected to carry the `unitSI` and
   `unitDimension` attributes of the core openPMD standard, and these must be consistent with the
   PALS units.

2. **The coordinate system of the field vectors.** The openPMD extension does not state whether
   the field components of a mesh are expressed in a curvilinear or in a Cartesian frame. In PALS
   the components are expressed in the coordinate system of the grid, which is positioned by
   `anchor`, `r_origin`, and `BodyShiftP` and whose longitudinal axis is set by `field_geometry`.
   The openPMD `gridCurvatureRadius` attribute covers the case of a grid curved in the
   {math}`(x, z)` plane only. A PALS `field_geometry` of `FOLLOWS_REF_GEOMETRY` in a `Bend` whose
   `ref_geometry` is `ARC` corresponds to a `gridCurvatureRadius` equal to the
   [`radius_ref`](#s:bend.params) of the bend, and all other settings of `field_geometry`
   correspond to a `gridCurvatureRadius` of zero.

3. **Phase and frequency.** The openPMD extension does not state how the oscillation frequency is
   related to the `harmonic` and `fundamentalFrequency` attributes. In PALS the frequency is
   `harmonic` times the `RFP` `frequency` of the element, and there is no separate component
   corresponding to `fundamentalFrequency`.

   The two standards use different conventions for the phase of an oscillating field. openPMD
   takes the physical field to be the real part of
   {math}`\widehat{\bf F} \, e^{-2 \pi i (f t + \text{RFphase})}` with `RFphase` in units of
   {math}`2\pi`, while PALS uses Eq. [](#fieldosc) with `phase` in radians. The same physical
   field is therefore obtained by taking the complex conjugate of the field data and setting
   ```{code} yaml
   phase = -2*pi*RFphase - phase_RF
   ```
   Writing data in the other direction reverses both steps. Note that a field read from an
   openPMD file without conjugating the data will have the wrong sign of its imaginary part, and
   hence the wrong sign of time dependence, while remaining correct at the phase where the field
   is purely real.

4. **Point samples.** The openPMD extension does not state whether the tabulated values are field
   values at the grid points or averages over a cell. In PALS they are the values at the points.

The openPMD extension describes field data on a grid only. The field representations that PALS
expects to add, listed in the next section, have no openPMD equivalent at present.

%---------------------------------------------------------------------------------------------------
(s:field.future)=
### Field Representations Not Yet in the Standard

The `GRID` representation is the most general way to describe a field but it is also the most
expensive to use and it does not by itself satisfy Maxwell's equations away from the grid points.
The following settings of `representation` are under discussion and are expected to be added:

```{code} yaml
GENERALIZED_GRADIENT  # Multipole coefficients as functions of the longitudinal position.
CYLINDRICAL_HARMONIC  # Expansion in cylindrical harmonic modes.
```

%---------------------------------------------------------------------------------------------------
(s:field.sharing)=
### Sharing a Field Description

A field description is commonly shared by many elements. For example, all magnets of a given type
in a storage ring are typically represented by the same measured field. Since `FieldP` is a
parameter group, it can be [named and inherited](#s:inherit.params) like any other:
```{code} yaml
- q_field:
    kind: FieldP
    fields:
      - field:
          representation: GRID
          file: "cesr-quad-field.h5"
          path: "/ExternalFieldMesh/"
          master_parameter: MagneticMultipoleP.Kn1
          master_value: 1.0

- q01w:
    kind: Quadrupole
    length: 0.6
    MagneticMultipoleP:
      Kn1: 0.37
    FieldP:
      inherit: q_field

- q02w:
    kind: Quadrupole
    length: 0.6
    MagneticMultipoleP:
      Kn1: -0.41
    FieldP:
      inherit: q_field
```
Here both quadrupoles use the same field data, scaled by their own `Kn1`.
