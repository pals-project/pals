(s:mag.mult.params)=
## MagneticMultipoleP: Magnetic Multipole Parameters

The `MagneticMultipoleP` parameter group describes magnetic multipoles associated with the lattice
element. For a multipole of order `N`, the magnetic field {math}`(B_x, B_y)`
at a point {math}`\bf r` in terms of the point's polar coordinates {math}`(r, \theta)` is
```{math}
:label: bbmult

B_y({\bf r}) + i \, B_x({\bf r}) = 
\frac{1}{N!}(B_n + i \, B_s) \, e^{-i(N+1)T} \, e^{iN\theta} \, r^N
```
where {math}`T` is the "tilt" of the `N`{sup}`th` multipole and {math}`B_n` and {math}`B_s` are
the normal and skew components of the field. `N` is defined such that 
{math}`N = 0` describes a dipolar multipole, {math}`N = 1` describes a quadrupolar multipole, etc.

The three parameters, {math}`T`, {math}`B_n` and {math}`B_s` are not independent and only two
are needed to specify a multipole. 
However, it is sometimes convenient to use all three. 
For example, {math}`B_n` and {math}`B_s` with {math}`N=0` can be used to describe 
an element with independent horizontal and vertical steerings while {math}`T` can be used
to represent rotational errors.

The components of `MagneticMultipoleP` for specifying a multipolar field of order `N` are:
```{code} yaml
tiltN:    # [rad] Tilt
BnN:      # [T/m^N] Normal component 
BsN:      # [T/m^N] Skew component
```

Alternatively, the field components can be specified using normalized values
```{code} yaml
KnN:      # [1/m^(N+1)] Normalized normal component 
KsN:      # [1/m^(N+1)] Normalized skew component
```
where the conversion between field and normalized components is:
```{math}
  (K_n, K_s) = \frac{q}{P_0} \, (B_n, B_s)
```
with {math}`q` being the charge of the reference particle and {math}`P_0` being the 
reference momentum.

Furthermore, the field and normalized values can be given in terms of the integrated strength.
Integrated values are specified with the letter 
`L` appended at the end of the name. Example:
```{code} yaml
MagneticMultipoleP:
  tilt7: 0.7        # Tilt of 7th order multipole
  Bn3: 27.0         # Normal multipole component of order 3.
  Bn2L: 3.47e1      # Length integrated normal multipole component of order 2.
```
The length integrated values are related to the non-integrated values via
```{code} yaml
  (BnL, BsL, KnL, KsL) = length * (Bn, Bs, Kn, Ks)
```
where `length` is the length of the element. The length integrated components thus have units of
`[T/m^(N-1)]` for `BnNL` and `BsNL` and `[1/m^N]` for `KnNL` and `KsNL`.

For a given element, when specifying a multipole of a given order, 
the two strength components must be of the same type.
That is, it is not permitted for one component to be length integrated and the other not,
as well as it is not permitted for one component to be a field and the other component to be normalized.
However, the multipole components of different order do not have to be of the same type.

When there is a change in reference energy or element length during a simulation
(something that happens after the PALS file has been parsed), the relationship
between normalized, unnormalized, length integrated, and non-length integrated components changes.
In this case, the components that have not been specified in the PALS file
should be calculated appropriately based upon the component that is specified in the file.
In the above example, `Bn3` is set to `27.0` so `Bn3` becomes the independent parameter 
and the dependent parameters `Bn3L`, `Kn3`, and `Kn3L` are calculated based on the
value of `Bn3`, `length`, and the reference momentum {math}`P_0`. 
Notice that this guideline is not something that PALS can in any way "enforce".
It is merely a "suggestion" from the lattice designer on how a simulation program should behave. 

With a `Bend` element, the reference line about which the multipoles are referenced to
may be curved. This is set by the `ref_geometry` parameter of the [`BendP`](#s:bend.params)
parameter group. If `ref_geometry` is set to `ARC`, the `multipole_geometry` parameter of
`BendP` will set how the multipoles are evaluated. See the `BendP` documentation for more details.

"Tapering parameters" account for the fact that, due to synchrotron radiation, the energy of a
beam at a particular point can be different from the reference value. There is an
associated tapering parameter for all of the field parameters:
```{code} yaml
Parameter       Associated Tapering Parameter
  BnN             BnN_taper
  BsN             BsN_taper
  KnN             KnN_taper
  KsN             KsN_taper
```
Additionally, there are four length integrated tapering parameters corresponding to the four
length integrated field parameters. The actual (total) field is the sum of the field plus
the tapering field. For example:
```{code} yaml
Bs2 (actual) = Bs2 + Bs2_taper
```

%---------------------------------------------------------------------------------------------------
(s:mag.mult.profiles)=
### Longitudinal Profiles

The field of Eq. [](#bbmult) is longitudinally uniform and hard edged: it has its full value from
the entrance end of the element to the exit end and is zero outside. The optional `profiles`
component multiplies the field by a **profile function** {math}`g(z)` of the longitudinal
position. This is the least expensive way to represent an element whose field is not
longitudinally uniform and it is the natural way to represent the field at the ends of an
element, that is the "fringe field". With a profile, the field of the multipoles of order `N` is
```{math}
:label: multprofile
{\bf B}(x, y, z) = g(z) \, {\bf B}_{hard}(x, y)
```
where {math}`{\bf B}_{hard}` is the field of Eq. [](#bbmult), including any tapering field, and
{math}`z` is the longitudinal position measured along the reference curve from the
[entrance end](#s:ent.exi) of the element. A profile applies to the normal and skew components of
its order alike.

The `profiles` component is a list of `profile` structures:
```{code} yaml
MagneticMultipoleP:
  profiles:
    - profile:
        ...             # Components of the first profile.
    - profile:
        ...             # Components of the second profile.
```
More than one profile is allowed since the multipoles of a magnet do not all fall off over the
same distance at the ends. The components of a `profile` are:
```{code} yaml
order: null           # [int] Multipole order the profile applies to.
function: null        # [enum] Profile function. Must be set.
entrance: null        # [struct] Profile at the entrance end.
exit: null            # [struct] Profile at the exit end.
z: null               # [m] Longitudinal positions. Used with `function` set to `TABLE`.
g: null               # [-] Profile values. Used with `function` set to `TABLE`.
```
A profile with `order` set applies to the multipoles of that order. A profile without `order`
applies to every order that no other profile names. It is an error for two profiles to have the
same `order` or for more than one profile to have no `order`. A multipole of an order that no
profile applies to is hard edged.

A profile multiplies the field and does not rescale it. The length integrated components keep
their meaning as `length` times the non integrated components, so the integral of the field of a
multipole along {math}`z` equals its length integrated component only where the integral of
{math}`g(z)` along {math}`z` equals `length`.

```{note}
Eq. [](#multprofile) does not satisfy Maxwell's equations. A multipole coefficient that varies
with {math}`z` implies longitudinal field components that Eq. [](#multprofile) does not include.
A profile therefore specifies the longitudinal variation of the transverse multipole coefficients
only, and a simulation program may add the longitudinal components that Maxwell's equations
imply. Where the neglected components matter, use the [`FieldP`](#s:field.params) group with the
[`GENERALIZED_GRADIENT`](#s:field.future) representation instead.
```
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
  :label: multprofends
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
  :label: multenge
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
- **TANH function**

  With `function` set to `TANH`, the function at an end is
  ```{math}
  :label: multtanh
  g_{end}(s) = \frac{1}{2} \left[ 1 + \tanh \! \left( \frac{s}{C_0} \right) \right]
  ```
where {math}`C_0`, in units of `[m]`, is the distance over which the field rises and is given as
the single coefficient of the `C` component.
%
- **POLYNOMIAL function**

  With `function` set to `POLYNOMIAL`, the function at an end is
  ```{math}
  :label: multpoly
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

A [`Bend`](#s:bend) describes the fringe field of its dipole component with the
[`edge1_int`](#s:bend.params) and `edge2_int` components of `BendP`. Where a profile applies to
the dipole component, that is to order 0, the profile describes the same fringe field. The values
of `edge1_int` and `edge2_int` then follow from the profile through the integral that defines
them, and it is an error for a value given in the lattice file to be inconsistent with the
profile.

Example of a quadrupole with an Enge profile at both ends, and a faster fall off for its order 5
component:
```{code} yaml
q01w:
  kind: Quadrupole
  length: 0.6
  MagneticMultipoleP:
    Kn1: 0.37
    Kn5: 1.2e3
    profiles:
      - profile:
          function: ENGE
          entrance:
            C: [0, 8.3]
          exit:
            C: [0, 8.3]
      - profile:
          order: 5
          function: ENGE
          entrance:
            C: [0, 14.0]
          exit:
            C: [0, 14.0]
```
Here the first profile applies to order 1 and the second to order 5. The field of order 1 rises
over roughly `1/8.3` meters at each end and the field of order 5 over roughly `1/14` meters. The
`z_edge` components are not given, so each transition is centered on an end of the element.
