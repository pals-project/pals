(c:field.mesh)=
# External Field Mesh

An **external field mesh** specifies the electric and/or magnetic fields due to a lattice element
at regularly spaced grid points. For example, the fields of an RF cavity or of a DC magnet. This
chapter defines the names and meanings of the data of an external field mesh, not how the data is
stored in a file. The [BeamPhysics extension](https://github.com/openPMD/openPMD-standard/blob/upcoming-2.0.0/EXT_BeamPhysics.md) of the openPMD standard is one way of storing it. A file may hold
several external field meshes.

Units are not set by this chapter. They are given by the file format that stores the data; in
openPMD files, by the `unitSI` and `unitDimension` attributes of each record.

%---------------------------------------------------------------------------------------------------
(s:field.mesh.version)=
## Version

**External Field Mesh, version 1.0.0**

The definitions in this chapter are versioned separately from the rest of PALS, so that other
standards, such as openPMD, can refer to a fixed version of them. Each version is tagged in the
PALS repository as `field-mesh-vMAJOR.MINOR.PATCH`, for example `field-mesh-v1.0.0`. A reference to this
chapter from outside PALS **should** name the version or the tag.

Versions follow [Semantic Versioning 2.0.0](https://semver.org): `MAJOR` is raised when an
attribute or record is removed, renamed, or changes meaning; `MINOR` when one is added; `PATCH`
for changes to wording only.

Changes:

- 1.0.0: First version, taken from the `External Mesh Fields` section of the openPMD BeamPhysics extension.

%---------------------------------------------------------------------------------------------------
(s:field.mesh.ac)=
## Oscillating Fields

Oscillating (AC) fields are described using complex numbers. The actual field is the real part of
```{math}
:label: beamphysics.fieldosc
Z \exp[-2 \pi i (f \, t + \text{RFphase})]
```
where {math}`Z` is the complex field, {math}`f` is the oscillation frequency, {math}`t` is the
time, and `RFphase` is a reference phase.

%---------------------------------------------------------------------------------------------------
(s:external.field.mesh.attributes)=
## External Field Mesh Attributes

- `axisLabels`
  - type: Required *(string array)*
  - description: Names of the grid axes. With Fortran-like ordering of the grid, the labels are
    `["z", "y", "x"]` or `["z", "theta", "r"]`. With C-like ordering of the grid, the labels are in
    the opposite order.

- `eleAnchorPt`
  - type: Required *(string)*
  - description: Point on the lattice element that the grid origin is referenced to. Possible
    values are `beginning`, `center`, and `end`. The `beginning` point is at the entrance end of
    the element, the `center` point is at the center of the element, and the `end` point is at the
    exit end of the element. All three points are on the reference orbit.

- `fieldScale`
  - type: Optional *(real)*
  - description: A scale factor for the fields. Default is 1.

- `fundamentalFrequency`
  - type: Optional *(real)*
  - description: The fundamental RF frequency. Used for AC fields.

- `gridCurvatureRadius`
  - type: Optional *(real)*
  - description: Only used with {math}`(x, y, z)` field components. A zero value (the default)
    indicates that the grid is rectilinear. A non-zero value indicates that the grid is curved.
    The curvature is in the {math}`(x, z)` plane, with positive {math}`x` pointing away from the
    center of curvature if `gridCurvatureRadius` is positive and toward it if negative.
    `gridCurvatureRadius` is the radius of the line {math}`x = 0` at constant {math}`y`.

- `gridGeometry`
  - type: Required *(string)*
  - description: The coordinate system of the grid. Either `rectangular`, for fields given as a
    function of {math}`(x, y, z)`, or `cylindrical`, for fields given as a function of
    {math}`(r, \theta, z)`.

- `gridLowerBound`
  - type: Required 3-vector *(int)*
  - description: Lower bound of the grid index. The grid upper bound is
    `gridLowerBound + gridSize - 1`.

- `gridOriginOffset`
  - type: Required 3-vector *(real)*
  - description: Cartesian (`x`, `y`, `z`) distance from `eleAnchorPt` to the grid origin.
    Cartesian coordinates are used here whatever the coordinates of the grid itself.

- `gridSize`
  - type: Required 3-vector *(int)*
  - description: Size of the grid.

- `gridSpacing`
  - type: Required 3-vector *(real)*
  - description: Spacing between grid points.

- `harmonic`
  - type: Required *(int)*
  - description: Harmonic number of the fundamental frequency. A value of zero means a DC field.

- `name`
  - type: Optional *(string)*
  - description: Name to identify the grid.

- `RFphase`
  - type: Optional *(real)*
  - description: Phase offset for oscillating fields, as in Eq. [](#beamphysics.fieldosc).
    Default is zero. The units are {math}`2\pi`, not radians.

%---------------------------------------------------------------------------------------------------
(s:external.field.mesh.records)=
## External Field Mesh Records

Each field component is a 3-dimensional table giving the field on a grid. With
{math}`(x, y, z)` field components, each component holds an {math}`(x, y, z)` spatial grid. With
{math}`(r, \theta, z)` field components, each component holds an {math}`(r, \theta, z)` spatial
grid; in this case, if the grid size in the {math}`\theta` direction is 1, the field is taken to
be axially symmetric.

A field component that is not present is zero everywhere.

- `electricField`
  - type: Optional 3-vector *(complex)*
  - description: Electric field. If the field is DC, only the real part should be nonzero. The
    components are {math}`(E_x, E_y, E_z)` or {math}`(E_r, E_\theta, E_z)`, according to
    `gridGeometry`.

- `magneticField`
  - type: Optional 3-vector *(complex)*
  - description: Magnetic field. If the field is DC, only the real part should be nonzero. The
    components are {math}`(B_x, B_y, B_z)` or {math}`(B_r, B_\theta, B_z)`, according to
    `gridGeometry`.
