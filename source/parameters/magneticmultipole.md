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

The optional `profiles` component gives the field of Eq. [](#bbmult) a longitudinal variation. It
is a list of `profile` structures, described in the
[Longitudinal Field Profiles](#s:field.profiles) section, each of which multiplies the field of the
multipoles of the orders it applies to, normal and skew alike, by a profile function
{math}`g(z)`. The field that
a profile multiplies is the field of Eq. [](#bbmult) including any tapering field. For a
[`Bend`](#s:bend), a profile that applies to the dipole component, order 0, also determines the
[`edge1_int`](#s:bend.params) and `edge2_int` components of `BendP`.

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
