(s:field.profiles)=
# Longitudinal Field Profiles

The fields of the [`MagneticMultipoleP`](#s:mag.mult.params),
[`ElectricMultipoleP`](#s:elec.mult.params), and [`SolenoidP`](#s:solenoid.params) parameter
groups are longitudinally uniform and hard edged: each has its full value from the entrance end of
the element to the exit end and is zero outside. A **profile** gives such a field a longitudinal
variation by multiplying it by a **profile function** {math}`g(z)`:
```{math}
:label: profilefield
{\bf F}(x, y, z) = g(z) \, {\bf F}_{hard}(x, y)
```
where {math}`{\bf F}_{hard}` is the hard edge field and {math}`z` is the longitudinal position
measured along the reference curve from the [entrance end](#s:ent.exi) of the element. This is the
least expensive way to represent an element whose field is not longitudinally uniform and it is
the natural way to represent the field at the ends of an element, that is the "fringe field".

`MagneticMultipoleP` and `ElectricMultipoleP` have an optional `profiles` component, which is a
list of `profile` structures, and `SolenoidP` has an optional `profile` component, which is a
single `profile` structure:
```{code} yaml
MagneticMultipoleP:
  profiles:
    - profile:
        ...             # Components of the first profile.
    - profile:
        ...             # Components of the second profile.
SolenoidP:
  profile:
    ...                 # Components of the profile.
```
The documentation of each group says which field its profiles multiply and gives an example.

A profile multiplies the field and does not rescale it. Where a group has length integrated
components, such as the `KnNL` components of `MagneticMultipoleP`, they keep their meaning as
`length` times the non integrated components. The integral of the field along {math}`z` therefore
equals the length integrated value only where the integral of {math}`g(z)` along {math}`z` equals
`length`.

```{note}
Eq. [](#profilefield) does not satisfy Maxwell's equations. A multipole coefficient that varies
with {math}`z` implies longitudinal field components, and a solenoid field that varies with
{math}`z` implies a radial field component, that Eq. [](#profilefield) does not include. A
profile therefore specifies the longitudinal variation of the hard edge field only, and a
simulation program may add the components that Maxwell's equations imply.
```

%---------------------------------------------------------------------------------------------------
(s:field.profile.components)=
## Profile Components

The components of a `profile` are:
```{code} yaml
order: null           # [int] Multipole order the profile applies to.
function: null        # [enum] Profile function. Must be set.
entrance: null        # [struct] Profile at the entrance end.
exit: null            # [struct] Profile at the exit end.
z: null               # [m] Longitudinal positions. Used with `function` set to `TABLE`.
g: null               # [-] Profile values. Used with `function` set to `TABLE`.
```
%
- **order**

  The `order` component is used in the `profiles` lists of `MagneticMultipoleP` and
`ElectricMultipoleP`. A profile with `order` set applies to the multipoles of that order, normal
and skew alike. A profile without `order` applies to every order that no other profile in the same
list names. It is an error for two profiles in a list to have the same `order` or for more than
one profile in a list to have no `order`. A multipole of an order that no profile applies to is
hard edged. More than one profile is allowed since the multipoles of a magnet do not all fall off
over the same distance at the ends. The `profile` of `SolenoidP` has no `order` component.
%
- **function**

  The `function` component selects the profile function. Possible settings are:
  ```{code} yaml
  HARD_EDGE   # Unity between the entrance and exit edges and zero outside.
  ENGE        # Enge function at each end.
  TANH        # Hyperbolic tangent at each end.
  POLYNOMIAL  # Polynomial in z at each end.
  TABLE       # Tabulated as a function of z.
  ```

  With all settings except `TABLE`, the profile is the product of a function that rises at the
entrance end and a function that falls at the exit end:
  ```{math}
  :label: profileends
  g(z) = g_{ent}(z - z_{ent}) \cdot g_{exit}(z_{exit} - z)
  ```
where {math}`z_{ent}` and {math}`z_{exit}` are the longitudinal positions of the entrance and exit
edges of the field and each of the two functions goes to unity for a large positive argument and
to zero for a large negative argument. The `entrance` and `exit` components give the parameters
of the two functions:
  ```{code} yaml
  entrance:
    z_edge: 0       # [m] Position of the entrance edge relative to the entrance end.
    C: null         # Coefficients of the entrance function.
  exit:
    z_edge: 0       # [m] Position of the exit edge relative to the exit end.
    C: null         # Coefficients of the exit function.
  ```
For the `POLYNOMIAL` setting, `entrance` and `exit` have in addition a `C_len` component, described
below. Each `z_edge` is measured along the reference curve from its own end of the element, with
a positive value meaning downstream, so that {math}`z_{ent}` is the `z_edge` of `entrance` and
{math}`z_{exit}` is `length` plus the `z_edge` of `exit`. The edge is the position of the step for
`HARD_EDGE`, the point where {math}`g_{end} = 1/2` for `TANH` and for `ENGE` with
{math}`C_0 = 0`, and the center of the transition region for `POLYNOMIAL`. The `HARD_EDGE`
setting uses `z_edge` only, and with `z_edge` zero at both ends it gives the same field as no
profile. If `entrance` or `exit` is not given, the corresponding end is hard edged with the step
at that end of the element.
%
- **ENGE function**

  With `function` set to `ENGE`, the function at an end is
  ```{math}
  :label: profileenge
  g_{end}(s) = \frac{1}{1 + \exp[P(-s)]}, \qquad
  P(s) = C_0 + C_1 \, s + C_2 \, s^2 + \ldots
  ```
with the {math}`C_n` given by the `C` component. This is the Enge function given with the
[`edge1_int` and `edge2_int`](#s:bend.params) components of `BendP`, with {math}`s` here measured
into the element, and the relation given there between {math}`C_1` and those field integrals
holds. The {math}`C_0` coefficient shifts the effective position of the edge and is therefore
redundant with `z_edge`. The units of {math}`C_n` are `[1/m^n]`.
%
- **TANH function**

  With `function` set to `TANH`, the function at an end is
  ```{math}
  :label: profiletanh
  g_{end}(s) = \frac{1}{2} \left[ 1 + \tanh \! \left( \frac{s}{C_0} \right) \right]
  ```
where {math}`C_0`, in units of `[m]`, is the distance over which the field rises and is given as
the single coefficient of the `C` component.
%
- **POLYNOMIAL function**

  With `function` set to `POLYNOMIAL`, the function at an end is
  ```{math}
  :label: profilepoly
  g_{end}(s) = \begin{cases}
    0 & s < -C_{len}/2 \\
    C_0 + C_1 \, s + C_2 \, s^2 + \ldots & -C_{len}/2 \le s \le C_{len}/2 \\
    1 & s > C_{len}/2
  \end{cases}
  ```
where the length {math}`C_{len}` of the transition region is given by the `C_len` component of
the `entrance` and `exit` structures. The transition region is centered on the edge, as for the
other settings. The coefficients are not checked for continuity at the ends of the transition
region. The units of {math}`C_n` are `[1/m^n]`. A polynomial profile is used where the field is
to be represented over a finite interval with a series whose derivatives are all finite, which is
a requirement of some tracking algorithms.
%
- **TABLE function**

  With `function` set to `TABLE`, the profile is given by the `z` and `g` components, which are
lists of equal length giving the profile value at a set of positions {math}`z`. The positions
must be in increasing order and need not be equally spaced. The profile is zero outside the range
of `z`. The `entrance` and `exit` components are not used. How the profile is evaluated between
the tabulated positions is not part of this standard.
