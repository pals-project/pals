(s:gengrad)=
# Generalized Gradient Expansion

A static magnetic field in a region free of current and of magnetized material can be written as an
expansion about a longitudinal axis whose coefficients are functions of the longitudinal position
{math}`z`. These functions are the generalized gradients. This chapter defines them and gives the
field in terms of them. In a lattice, they are tabulated in a [`FieldP`](#s:field.gengrad) field
source with `representation` set to `GENERALIZED_GRADIENT`.

The formalism is that of Van der Schueren et al. {footcite:p}`VanderSchueren:Field` with the
restriction that the curvature of the longitudinal axis, which is {math}`h` in the paper and is
`g_ref` here, is constant.

The field is expressed in the coordinates {math}`(x, y, z)` of the field source. The longitudinal
axis, {math}`x = y = 0`, passes through the origin of the field source, and {math}`z` is the
distance along the axis from the origin. As described in the
[Field Source Coordinates](#s:field.geometry) section, the axis is either an arc or a straight line:
- In a [`Bend`](#s:bend) whose `field_geometry` gives an axis that follows the reference arc, which is
  the default, the axis is an arc in the {math}`(x, z)` plane whose curvature is the `g_ref` component
  of [`BendP`](#s:bend.params).
- In all other cases the axis is a straight line, and the equations below hold with the terms in
  `g_ref` dropped.

The curvature of an arc is the same over the whole of the tabulated range, including any part of the
range that is beyond the ends of the element.

The field is determined by the **generalized gradients**, which are the functions
```{math}
:label: gengradfunc
a_N(z) = \left. \frac{\partial^N B_x}{\partial x^N} \right|_{x = y = 0}, \qquad
b_N(z) = \left. \frac{\partial^N B_y}{\partial x^N} \right|_{x = y = 0}, \qquad
b_s(z) = \left. B_z \right|_{x = y = 0}
```
The multipole order {math}`N` follows the same convention as the
[`MagneticMultipoleP`](#s:mag.mult.params) group, that is {math}`N = 0` is a dipolar term,
{math}`N = 1` is a quadrupolar term, and so on. The paper numbers the orders starting from one, so
{math}`a_N` and {math}`b_N` here are {math}`a_{N+1}` and {math}`b_{N+1}` in the paper.
The {math}`b_N` are the normal and the {math}`a_N` are the skew generalized gradients. Where the
field is longitudinally uniform, they reduce to the `BnN` and `BsN` components of
`MagneticMultipoleP`, with the multipoles being [horizontally pure](#s:bend.multipoles) if
the axis is an arc. This is true whether `field_geometry` is `VERTICALLY_PURE` or
`HORIZONTALLY_PURE`. For a straight axis, {math}`b_s` similarly reduces to the `Bsol` component of
[`SolenoidP`](#s:solenoid.params). With a parenthesized superscript denoting a derivative with
respect to {math}`z`, the units of {math}`a_N^{(i)}` and {math}`b_N^{(i)}` are `[T/m^(N+i)]` and the
units of {math}`b_s^{(i)}` are `[T/m^i]`.

```{note}
The generalized gradients here are not the same as the generalized gradients of the expansion in
cylindrical coordinates formulated by Venturini and Dragt {footcite:p}`Venturini:magmaps`. There,
each function has a single azimuthal symmetry. Here, the functions are derivatives with respect
to {math}`x` on the axis, and a field with a given azimuthal symmetry generally needs more than one
function where it varies with {math}`z`. For example, with a straight axis, a quadrupole field with
perfect quadrupole symmetry has {math}`b_3 = -b_1''/2`, and an axisymmetric solenoid field has
{math}`a_1 = -b_s'/2`. Generalized gradients computed for the cylindrical expansion must therefore
be converted before they are used in a `GENERALIZED_GRADIENT` field source.
```

The field components, along the local {math}`x`, {math}`y`, and {math}`z` axes at the observation
point, are
```{math}
:label: gengradfield
B_x &= \sum_{n=0}^\infty \sum_{j=0}^\infty C_{n+1,j}(z) \, \frac{x^n}{n!} \, \frac{y^j}{j!} \\
B_y &= \sum_{n=0}^\infty \sum_{j=0}^\infty C_{n,j+1}(z) \, \frac{x^n}{n!} \, \frac{y^j}{j!} \\
B_z &= \frac{1}{1 + \text{g\_ref} \, x} \,
       \sum_{n=0}^\infty \sum_{j=0}^\infty C'_{n,j}(z) \, \frac{x^n}{n!} \, \frac{y^j}{j!}
```
where a prime denotes a derivative with respect to {math}`z`. The coefficients
{math}`C_{n,j}` with {math}`j = 0` and {math}`j = 1` are given by the generalized gradients
```{math}
:label: gengradstart
C'_{0,0} = b_s, \qquad C_{n+1,0} = a_n, \qquad C_{n,1} = b_n \qquad (n \ge 0)
```
and the rest are given by the recursion relation
```{math}
:label: gengradrecur
C_{n,j+2} = {} &- C_{n+2,j} - (2n + 1) \, \text{g\_ref} \, C_{n+1,j}
                - n^2 \, \text{g\_ref}^2 \, C_{n,j} - C''_{n,j} \\
               &- 2 n \, \text{g\_ref} \, C_{n-1,j+2}
                - n \, (n - 1) \, \text{g\_ref}^2 \, C_{n-2,j+2}
```
Only derivatives of {math}`C_{0,0}` appear in these equations, and the terms where an index would be
negative have a factor of zero. Through second order in {math}`x` and {math}`y` the field is
```{math}
:label: gengradlow
B_x &= a_0 + a_1 \, x + b_1 \, y + \tfrac{1}{2} \, a_2 \, x^2 + b_2 \, x \, y
       + \tfrac{1}{2} \, C_{1,2} \, y^2 \\
B_y &= b_0 + b_1 \, x - (a_1 + \text{g\_ref} \, a_0 + b_s') \, y + \tfrac{1}{2} \, b_2 \, x^2 \\
    &\quad + C_{1,2} \, x \, y - \tfrac{1}{2} \, (b_2 + \text{g\_ref} \, b_1 + b_0'') \, y^2 \\
B_z &= b_s + (a_0' - \text{g\_ref} \, b_s) \, x + b_0' \, y
       + (\tfrac{1}{2} \, a_1' - \text{g\_ref} \, a_0' + \text{g\_ref}^2 \, b_s) \, x^2 \\
    &\quad + (b_1' - \text{g\_ref} \, b_0') \, x \, y
       - \tfrac{1}{2} \, (a_1' + \text{g\_ref} \, a_0' + b_s'') \, y^2
```
with
```{math}
C_{1,2} = -a_2 - \text{g\_ref} \, a_1 + \text{g\_ref}^2 \, a_0 + 2 \, \text{g\_ref} \, b_s' - a_0''
```

%---------------------------------------------------------------------------------------------------

```{footbibliography}
```
