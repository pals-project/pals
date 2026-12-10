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
  GRID                  # Field tabulated on a grid of points.
  GENERALIZED_GRADIENT  # Multipole coefficients as functions of the longitudinal position.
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

A field source never removes a field that the element's other parameter groups give. In
particular, a parameter named by the `master_parameter` component of a field source scales that
source as in Eq. [](#fieldmaster) and otherwise contributes exactly as it would if the source
were not present. Whether the field of a parameter that is also represented by a field source
should be counted is a question for the lattice designer, who answers it by what is put in the
file, in the same way as for the normalized and length integrated multipole components of
[`MagneticMultipoleP`](#s:mag.mult.params).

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
(s:field.gengrad)=
### GENERALIZED_GRADIENT: Multipole Coefficients as Functions of z

With `representation` set to `GENERALIZED_GRADIENT`, the field is given by the multipole
coefficients of the element as functions of the longitudinal position {math}`z`, together with as
many of their {math}`z` derivatives as are needed to reconstruct the field away from the
reference curve. Unlike a longitudinal profile applied to the multipole parameters, this
representation satisfies Maxwell's equations within the tabulated range, to the order at which
the expansion is truncated. Unlike a field tabulated on a grid, the data is one
dimensional and so is small enough to be kept in the PALS file itself.

This representation is appropriate for a static magnetic field in a region free of current and of
magnetized material. In such a region the field derives from a scalar potential
{math}`V` satisfying {math}`\nabla^2 V = 0`, with {math}`{\bf B} = -\nabla V`.
The `harmonic` component of a `GENERALIZED_GRADIENT` source must therefore be zero.

%---------------------------------------------------------------------------------------------------
(s:field.gengrad.expansion)=
#### The Expansion

The **generalized gradients** of order {math}`N` are the functions {math}`b_N(z)` and
{math}`a_N(z)` appearing in the expansion of the potential
```{math}
:label: gengradpot
V(r, \theta, z) = -\sum_{N = 0}^{\infty} \, \sum_{k = 0}^{\infty} \,
  \frac{(-1)^k}{4^k \, k! \, (k + N + 1)!} \, r^{2k + N + 1} \,
  \left[ a_N^{(2k)}(z) \, \cos((N+1) \, \theta) +
         b_N^{(2k)}(z) \, \sin((N+1) \, \theta) \right]
```
where {math}`(r, \theta, z)` are the polar coordinates of the observation point and a
parenthesized superscript denotes a derivative with respect to {math}`z`, so that
{math}`b_N^{(j)} = d^j b_N / dz^j`.
The multipole order {math}`N` follows the same convention as the
[`MagneticMultipoleP`](#s:mag.mult.params) group, that is {math}`N = 0` is a dipolar term,
{math}`N = 1` is a quadrupolar term, and so on. The coefficients
{math}`a_N` and {math}`b_N` are chosen such that the {math}`k = 0` terms of
Eq. [](#gengradpot) reproduce Eq. [](#bbmult) with
```{code} yaml
  (Bn, Bs) = (b_N(z), a_N(z))
```
so that {math}`b_N` is the normal and {math}`a_N` is the skew generalized gradient and both
reduce to the corresponding component of `MagneticMultipoleP` where the field is longitudinally
uniform. Their units are those of `BnN` and `BsN`, that is `[T/m^N]`, and the units of
{math}`b_N^{(j)}` are `[T/m^(N+j)]`.

Each {math}`k` in Eq. [](#gengradpot) is the next term of the expansion of the field in the
transverse distance from the reference curve, and the {math}`k`-th term requires the
{math}`2k`-th derivative of the generalized gradient. Truncating the sum over {math}`k` in
Eq. [](#gengradpot) gives a potential that still satisfies Laplace's equation through the
corresponding order in the transverse distance, so that the field derived from the truncated
potential satisfies Maxwell's equations to that order.

The field follows from {math}`{\bf B} = -\nabla V`. With {math}`m = N+1` and
```{math}
\alpha_{N,k} = \frac{(-1)^k}{4^k \, k! \, (k + m)!}
```
the field components of the order {math}`N` term are
```{math}
:label: gengradfield
\begin{align}
B_r      &= \sum_{k} \alpha_{N,k} \, (2k + m) \, r^{2k + m - 1}
            \left[ a_N^{(2k)} \cos m\theta + b_N^{(2k)} \sin m\theta \right] \\
B_\theta &= \sum_{k} \alpha_{N,k} \, m \, r^{2k + m - 1}
            \left[ b_N^{(2k)} \cos m\theta - a_N^{(2k)} \sin m\theta \right] \\
B_z      &= \sum_{k} \alpha_{N,k} \, r^{2k + m}
            \left[ a_N^{(2k+1)} \cos m\theta + b_N^{(2k+1)} \sin m\theta \right]
\end{align}
```
Note that {math}`B_z` requires the odd derivatives of the generalized gradients. A term of the
expansion at index {math}`k` therefore needs derivatives through index {math}`2k+1`.

There is in addition an **axisymmetric** term, the term with no {math}`\theta` dependence, which
describes the field of a solenoid. Writing {math}`b_{sol}(z)` for the longitudinal field on the
reference curve, the axisymmetric field is
```{math}
:label: gengradsol
\begin{align}
B_z &= \sum_{k \ge 0} \beta_k \, r^{2k} \, b_{sol}^{(2k)}(z) \\
B_r &= \sum_{k \ge 1} \beta_k \, 2k \, r^{2k-1} \, b_{sol}^{(2k-1)}(z),
  \qquad \beta_k = \frac{(-1)^k}{4^k \, (k!)^2}
\end{align}
```
with {math}`B_\theta = 0`. This is the field {math}`{\bf B} = -\nabla V_0` of the potential
{math}`V_0 = -\sum_k \beta_k \, r^{2k} \, G^{(2k)}(z)` with {math}`G' = b_{sol}`, and the index
{math}`k` labels the same term of {math}`V_0` in both components. The {math}`k = 0` term is
{math}`B_z = b_{sol}(z)` and the {math}`k = 1` term is
{math}`B_z = -\frac{r^2}{4} b_{sol}''(z)`, {math}`B_r = -\frac{r}{2} b_{sol}'(z)`. The
{math}`B_r` of the {math}`k = 1` term is the familiar lowest order radial field of a solenoid, and
{math}`b_{sol}` reduces to the `Bsol` component of [`SolenoidP`](#s:solenoid.params) where the
field is longitudinally uniform. Its units are `[T]`.

Eqs. [](#gengradpot) through [](#gengradsol) hold in straight, Cartesian coordinates and do not
satisfy Laplace's equation in the curvilinear coordinates of a curved reference curve.
For an element whose reference curve is curved, the [`field_geometry`](#s:field.common) component
of a `GENERALIZED_GRADIENT` source must therefore be set to `CHORD`, `ENTRANCE_COORDS`, or
`EXIT_COORDS`. The axis of the expansion, {math}`r = 0`, is then the straight longitudinal axis
of the field source, which passes through the origin of the field source in the direction that
the setting selects. A generalized gradient expansion in curvilinear coordinates is not part of
this standard. A tilt of the expansion as a whole is represented by the `z_rot` component of the
source's [`BodyShiftP`](#s:bodyshift.params) group and not by a `tilt` component.

%---------------------------------------------------------------------------------------------------
(s:field.gengrad.components)=
#### Components

The components of a `GENERALIZED_GRADIENT` source, in addition to the
[components common to all field sources](#s:field.common), are:
```{code} yaml
n_deriv_max: null     # [int] Highest derivative index supplied. Must be set.
z0: 0                 # [m] Position of the first table point from the field origin.
dz: null              # [m] Spacing of the table points.
n_z: null             # [int] Number of table points.
z: null               # [m] Table positions. Alternative to z0, dz, and n_z.
terms: null           # [list] The generalized gradients. Must be set.
```
The generalized gradients and their derivatives are tabulated at `n_z` equally spaced
longitudinal positions starting at `z0` and spaced by `dz`, all measured from the origin of the
field source. Alternatively, the `z` component gives the positions explicitly as a list in
increasing order, in which case `dz` and `n_z` are not used. The field of the source is zero
outside the tabulated range.

Each entry of the `terms` list is one generalized gradient:
```{code} yaml
terms:
  - order: null         # [int] Multipole order N. Not used for an axisymmetric term.
    component: null     # [enum] NORMAL, SKEW, or AXISYMMETRIC. Must be set.
    derivatives:        # [list] Derivative index 0 through n_deriv_max at each table point.
      - [ ... ]         # Values at the first table point.
      - [ ... ]         # Values at the second table point.
```
The `component` setting selects which function the entry tabulates:
```{code} yaml
NORMAL          # The normal generalized gradient b_N of Eq. (gengradpot).
SKEW            # The skew generalized gradient a_N of Eq. (gengradpot).
AXISYMMETRIC    # The on-axis longitudinal field b_sol of Eq. (gengradsol).
```
The `order` component gives the multipole order {math}`N` and is required for the `NORMAL` and
`SKEW` settings. It is not used with `AXISYMMETRIC`.

The `derivatives` component is a list with one entry per table point, each entry being the
`n_deriv_max` + 1 values {math}`b_N^{(0)}, b_N^{(1)}, \ldots, b_N^{(n\_deriv\_max)}` at that
point. The derivatives are given rather than computed from the tabulated values of
{math}`b_N` since numerical differentiation of a table amplifies the noise of the data, and the
higher derivatives are what set the accuracy of the field away from the reference curve.
A multipole term {math}`k` of Eq. [](#gengradfield) needs derivatives through index
{math}`2k+1`, the odd derivative entering through {math}`B_z`. An axisymmetric term {math}`k` of
Eq. [](#gengradsol) needs derivatives through index {math}`2k` only. The expansion of an entry
includes every term whose derivatives are supplied, that is the terms {math}`k = 0` through
{math}`k_{max}`, with {math}`k_{max} = \lfloor (\text{n\_deriv\_max} - 1)/2 \rfloor` for a
`NORMAL` or `SKEW` entry and {math}`k_{max} = \lfloor \text{n\_deriv\_max}/2 \rfloor` for an
`AXISYMMETRIC` entry. All of the field components of an entry are truncated at the same
{math}`k`, which keeps the field of the entry the gradient of a truncated potential. A field built
from more terms in one field component than in another is not curl free. Since the field of each
entry is the gradient of a potential of its own, different entries may be truncated at different
{math}`k`. A `NORMAL` or `SKEW` entry needs at least the first derivative, so `n_deriv_max` must
be at least 1 if the `terms` list has such an entry.

Since the `derivatives` lists can be long, it is often convenient to keep them in a separate file
using an [`include`](#s:includefiles). An included file is inserted verbatim at the point of the
`include`, so in the example below the file `q01w-gengrad.subpals.yaml` holds the
`derivatives:` key and its list.

Example of a quadrupole whose field is given through the second term of the expansion, that is
through {math}`k = 1`:
```{code} yaml
q01w:
  kind: Quadrupole
  length: 0.6
  MagneticMultipoleP:
    Kn1: 0.37
  FieldP:
    fields:
      - field:
          representation: GENERALIZED_GRADIENT
          anchor: CENTER
          master_parameter: MagneticMultipoleP.Kn1
          master_value: 0.37
          n_deriv_max: 3
          z0: -0.4
          dz: 0.01
          n_z: 81
          terms:
            - order: 1
              component: NORMAL
              include: "q01w-gengrad.subpals.yaml"
```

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
MULTIPOLE_PROFILE     # Longitudinal profile applied to the multipole parameters of the element.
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
