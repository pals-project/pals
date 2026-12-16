(s:fringe.params)=
## FringeP: Fringe Field Parameters

A "hard edged" fringe have zero length. It starts and stops abruptly at the element ends. 
A "soft edge" fringe has a more realistic field that falls off over a finite distance. A full
description of a magnet is a body model plus a fringe model at each end. 
The `FringeP` group sets the fringe model. 
There are many fringe models in use among programs, and `FringeP` gives a few standard
ones and allows programs to add their own.

A fringe model applies to the fields in the [`MagneticMultipoleP`](#s:mag.mult.params),
[`ElectricMultipoleP`](#s:elec.mult.params), [`BendP`](#s:bend.params), and
[`SolenoidP`](#s:solenoid.params) groups.

The components of this group and their defaults are:
```{code} yaml
FringeP:
  fringe_at: NO_END        # [enum] Where fringe is applied. Default for Bends is BOTH_ENDS.
  model: HARD_EDGE         # [enum] Fringe model.
  entrance:                # Model parameters for the entrance end.
  exit:                    # Model parameters for the exit end.
```
The `entrance` and `exit` components hold the parameters of models that need them, and are
described with those models below.

A simulation program may define fringe models of its own. Such a model is an
[extension](#s:extension-syntax) enum value of `model`, and any parameters it needs are placed
in a subgroup named for the program, in the same way as in [`TrackingP`](#s:tracking.params).
Example, with `SciBmad_` declared as an extension prefix:
```{code} yaml
FringeP:
  model: SciBmad_soft_quad
  SciBmad:
    f1: 0.02
    ...
```

### `FringeP` parameters

- **fringe_at**

  The `fringe_at` parameter sets which ends of the element have a fringe.
  Possible settings are:
  ```{code} yaml
  BOTH_ENDS       # Fringe at both ends. Default for a Bend.
  ENTRANCE_END    # Fringe at the entrance end only.
  EXIT_END        # Fringe at the exit end only.
  NO_END          # No fringe at either end. Default for all other elements.
  ```
  An end without a fringe is treated as if `model` were `NONE` at that end.
  `fringe_at` is useful, for example, when a magnet is described by more than one element and
  the boundaries between those elements are not physical ends of the magnet.
%
- **model**

  The `model` parameter sets the fringe model. Possible settings are:
  ```{code} yaml
  HARD_EDGE           # Default. Fringe kick of the hard edged field.
  LINEAR              # Bend only. Linear dipole fringe kick.
  HWANG_LEE           # Bend only. Second order dipole fringe map of Hwang and Lee.
  FIELD_DERIVATIVES   # Field in the fringe region given by its on-axis derivatives.
  NONE                # No fringe effect.
  ```

  With `HARD_EDGE`, the fringe kick at an end is the kick in the limit that the longitudinal
  extent of the fringe goes to zero. This kick depends only on the fields of the element, so no
  further parameters are needed. For an element other than a `Bend`, the kick from the magnetic
  multipole fields is given by the [hard edge multipole map](#s:hard.edge.mult.fringe) below.
  For a `Bend`, and for the other fields of any element, how accurately the kick is computed is
  left to the program.

  With `NONE`, there is no fringe effect. The resulting field does not satisfy Maxwell's
  equations at the element ends, but this is how many programs model elements and so
  `NONE` is useful for comparisons.

  `LINEAR` and `HWANG_LEE` are thin maps for the fringe of a bend, applied at each end in place
  of `HARD_EDGE`. `FIELD_DERIVATIVES` instead describes the field through a fringe region of
  finite length. These models are described below.

For comparison with Bmad, the Bmad `fringe_type` settings that have a `FringeP` equivalent are:

| Bmad `fringe_type` | Element | `FringeP` `model` |
|---|---|---|
| `none` | All | `NONE` |
| `basic_bend` | Bend | `HWANG_LEE` |
| `hard_edge_only` | Bend | `HWANG_LEE` with `edge1_int` and `edge2_int` zero |
| `linear_edge` | Bend | `LINEAR` |
| `full` | Bend | `HARD_EDGE` |
| `hard_edge_only` | Other | `HARD_EDGE` |

(s:hard.edge.mult.fringe)=
### Hard edge multipole map

For an element other than a `Bend`, the `HARD_EDGE` model computes the fringe kick of the
[`MagneticMultipoleP`](#s:mag.mult.params) fields with the map Bmad uses for its magnetic
multipole hard edge fringe. The map is from Forest {footcite:p}`Forest:BeamDynamics`
(Eqs. 13.29 and 13.31). It is given in `KINETIC_AND_MOMENTUM`
[phase space coordinates](#s:phase.space) in body coordinates.

For order {math}`N`, let {math}`C_N` be the coefficient of {math}`(x + i y)^N` in the normalized
field {math}`(q/P_0) (B_y + i B_x)` of the [`MagneticMultipoleP`](#s:mag.mult.params) group:
```{math}
  C_N = \frac{q}{q_0} \, \frac{\text{KnN} + i \, \text{KsN}}{N!} \, e^{-i (N + 1) \, \text{tiltN}}
```
where {math}`q` is the charge of the particle and {math}`q_0` the charge of the reference particle.
The dipole order {math}`N = 0` is not included; only orders {math}`N \ge 1` have a fringe kick
with this map. With
```{math}
  a_N = \mp \frac{C_N}{4 \, (N + 2) \, (1 + p_z)}, \qquad
  c_N = \frac{N + 3}{N + 1}
```
where the upper sign is for the entrance end and the lower sign for the exit end of a particle
traveling in the {math}`+s` direction, define
```{math}
\begin{aligned}
  f^x &= \sum_{N \ge 1} \text{Re} \left[ a_N \, (x + i y)^{N+1} \, (x - i \, c_N \, y) \right] \\
  f^y &= \sum_{N \ge 1} \text{Re} \left[ a_N \, (x + i y)^{N+1} \, (y + i \, c_N \, x) \right]
\end{aligned}
```
These are evaluated at the coordinates {math}`(x, y)` before the map. The map is
```{math}
\begin{aligned}
  x_f &= x - f^x, \qquad y_f = y - f^y \\
  p_{x,f} &= \frac{\left( 1 - \partial_y f^y \right) p_x + \partial_x f^y \, p_y}{D}, \qquad
  p_{y,f} = \frac{\partial_y f^x \, p_x + \left( 1 - \partial_x f^x \right) p_y}{D} \\
  z_f &= z + \frac{p_{x,f} \, f^x + p_{y,f} \, f^y}{1 + p_z}
\end{aligned}
```
with
```{math}
  D = \left( 1 - \partial_x f^x \right) \left( 1 - \partial_y f^y \right) - \partial_y f^x \, \partial_x f^y
```
and {math}`p_z` unchanged. The subscript {math}`f` marks the coordinates after the map.

### LINEAR fringe model

The `LINEAR` model is the linear dipole fringe kick of MAD. It may only be used with a `Bend`
element. With {math}`e`, {math}`I_e`, and {math}`g` as defined for the `HWANG_LEE` model below, the
kick at each end is
```{math}
  \Delta p_x = g \tan e \; x, \qquad
  \Delta p_y = -g \tan \left( e - \frac{2 \, I_e \, g \, (1 + \sin^2 e)}{\cos e} \right) y
```
with the other phase space coordinates unchanged.

### HWANG_LEE fringe model

The `HWANG_LEE` model is a second order map for the fringe of a dipole with a finite pole face
angle. It is the map Bmad uses for a `Bend` with Bmad's default `fringe_type` of `basic_bend`.
The map is adapted from Hwang and Lee {footcite:p}`Hwang:DipoleFringe`, with the addition of
quadrupole terms from Iselin {footcite:p}`Iselin:MADPhysics`. `HWANG_LEE` may only be used with a
`Bend` element.

The map uses the following parameters:

| Symbol | Parameter | Description |
|---|---|---|
| {math}`e` | `BendP.e1` or `BendP.e2` | Pole face angle at the entrance or exit end. |
| {math}`I_e` | `BendP.edge1_int` or `BendP.edge2_int` | Fringe field integral at the entrance or exit end. |
| {math}`g` | `MagneticMultipoleP.Kn0` | Normalized dipole field. |
| {math}`K_1` | `MagneticMultipoleP.Kn1` | Normalized quadrupole field. |

For a particle whose charge {math}`q` differs from the charge {math}`q_0` of the reference
particle, {math}`g` and {math}`K_1` are multiplied by {math}`q/q_0`.
All other fields of the element, including skew components, higher order multipoles,
and electric multipoles, have no fringe kick with this model. The pole face curvatures `h1` and
`h2` are not used.

The map is applied at each end of the bend with the particle coordinates in body coordinates.
At each end, the {math}`x` axis is perpendicular to the reference curve and not along the pole
face. The pole face angle enters only through {math}`e` in the equations below. The map is given
in `KINETIC_AND_MOMENTUM` [phase space coordinates](#s:phase.space) {math}`(x, p_x, y, p_y, z, p_z)`.
A program that uses other phase space coordinates converts to these coordinates to apply the map.
Bmad's setting of `fringe_type` to `hard_edge_only` corresponds to `HWANG_LEE` with the
fringe field integral {math}`I_e` set to zero.

The map is generated by the Lie generator {math}`\Omega = K + B` where {math}`K` is independent of
the transverse momenta and {math}`B` is linear in them:
```{math}
\begin{aligned}
  K &= \frac{(x^2 - y^2) \, g \, \tan e}{2}
    + \frac{c_{y2} \, y^2 + c_{x3} \, x^3 + c_{xy2} \, x \, y^2}{1 + p_z} \\
  B &= B_1 + B_2 + B_3 = b \tan^2 e \; x^2 \, p_x - b \sec^2 e \; y^2 \, p_x
    - 2 \, b \tan^2 e \; x \, y \, p_y
\end{aligned}
```
with
```{math}
\begin{aligned}
  c_{y2} &= g^2 \sec^3 e \, (1 + \sin^2 e) \, I_e, &
  c_{x3} &= \frac{4 \, K_1 \tan e - g^2 \tan^3 e}{12}, \\
  c_{xy2} &= \frac{-4 \, K_1 \tan e + g^2 \tan e \sec^2 e}{4}, &
  b &= \pm \frac{g}{2 \, (1 + p_z)}
\end{aligned}
```
For a particle traveling in the {math}`+s` direction, the entrance end uses `e1` and `edge1_int`
with the {math}`+` sign for {math}`b`, and the exit end uses `e2` and `edge2_int` with the
{math}`-` sign.

The map is the product
```{math}
  \mathcal{M} = \exp(:\!K/2\!:) \, \exp(:\!B_1\!:) \, \exp(:\!B_2\!:) \, \exp(:\!B_3\!:) \, \exp(:\!K/2\!:)
```
where each factor is evaluated exactly and the particle goes through the factors in the order
written. Since {math}`\{K, \{K, B\}\} = 0`, this map agrees with {math}`\exp(:\!\Omega\!:)` through
second order in the transverse coordinates, and it is exactly symplectic.
With the right hand sides evaluated using the coordinates at the start of each factor, and with
{math}`p_z` unchanged by every factor, the factors are:

- {math}`\exp(:\!K/2\!:)`:
  ```{math}
  \Delta p_x = \frac{1}{2} \frac{\partial K}{\partial x}, \qquad
  \Delta p_y = \frac{1}{2} \frac{\partial K}{\partial y}, \qquad
  \Delta z = -\frac{1}{2} \frac{\partial K}{\partial p_z}
  ```
- {math}`\exp(:\!B_1\!:)`: with {math}`u = 1 + b \tan^2 e \; x`,
  ```{math}
  x \rightarrow \frac{x}{u}, \qquad
  p_x \rightarrow p_x \, u^2, \qquad
  \Delta z = \frac{b \tan^2 e \; x^2 \, p_x}{1 + p_z}
  ```
  The particle is lost if {math}`u \le 0`.
- {math}`\exp(:\!B_2\!:)`:
  ```{math}
  \Delta x = b \sec^2 e \; y^2, \qquad
  \Delta p_y = -2 \, b \sec^2 e \; y \, p_x, \qquad
  \Delta z = -\frac{b \sec^2 e \; y^2 \, p_x}{1 + p_z}
  ```
- {math}`\exp(:\!B_3\!:)`: with {math}`w = \exp(2 \, b \tan^2 e \; x)`,
  ```{math}
  \Delta p_x = -2 \, b \tan^2 e \; y \, p_y, \qquad
  y \rightarrow y \, w, \qquad
  p_y \rightarrow \frac{p_y}{w}, \qquad
  \Delta z = -\frac{2 \, b \tan^2 e \; x \, y \, p_y}{1 + p_z}
  ```

Tracking backwards in time uses the exact inverse map, which is the product of the inverse
factors, each obtained by changing the sign of its generator, in reverse order.

### FIELD_DERIVATIVES fringe model

With the `FIELD_DERIVATIVES` model, the magnetic field in a fringe region around an end is
given by its derivatives on the reference curve as functions of {math}`s`. The field off the
reference curve follows from Maxwell's equations. This is the description used by Xsuite.
Example:
```{code} yaml
FringeP:
  model: FIELD_DERIVATIVES
  entrance:
    s_range: [-0.04, 0.04]                  # [m] Fringe region relative to the entrance end.
    Bn1:  {poly: [0, 0, 1.17e3, -9.8e3]}    # [T/m] Polynomial coefficients.
    Bsol: {quartic: [0, 0, 1.2, 0, 0.048]}  # [T] Quartic set by end values and integral.
  exit:
    s_range: [-0.04, 0.04]
    ...
```

The components of `entrance` and `exit` are:

- **s_range**

  The fringe region {math}`s_0 \le s \le s_1` where `s_range` is {math}`[s_0, s_1]`. The
  positions are measured along the reference curve from the end of the element, with positive
  values in the {math}`+s` direction. The region may extend outside the element.
%
- **BnN, BsN, Bsol**

  The field derivatives on the reference curve as functions of {math}`s`:
  ```{math}
  \text{BnN}(s) = \left. \frac{\partial^N B_y}{\partial x^N} \right|_{x = y = 0}, \qquad
  \text{BsN}(s) = \left. \frac{\partial^N B_x}{\partial x^N} \right|_{x = y = 0}, \qquad
  \text{Bsol}(s) = B_s(0, 0, s)
  ```
  With constant values these are the [`MagneticMultipoleP`](#s:mag.mult.params) `BnN` and
  `BsN` and the [`SolenoidP`](#s:solenoid.params) `Bsol` of the body. The normalized
  `KnN`, `KsN`, and `Ksol` may be used instead, with the same conversion as in those groups.
  Each is a function of {math}`s` given in one of two forms:
  ```{code} yaml
  poly: [c0, c1, ..., cm]             # f(s) = sum of c_k (s - s_0)^k
  quartic: [f0, df0, f1, df1, F]      # Quartic polynomial with
                                      #   f(s_0) = f0, f'(s_0) = df0, f(s_1) = f1, f'(s_1) = df1,
                                      #   and the integral of f from s_0 to s_1 equal to F.
  ```
  The `quartic` form makes it easy to match the field to the body field at one end of the
  region and to zero at the other, and to set the integrated field.

In the fringe region, the field of the element is replaced by the field these derivatives
describe. A derivative that is not given is zero in the region. There is no hard edge kick at
an end that has a fringe region. If `entrance` or `exit` is not given, that end has the
`HARD_EDGE` fringe.

With {math}`h` being the curvature of the reference curve (`g_ref` for a `Bend`, zero
otherwise), taken as constant through the region, the field is {math}`\mathbf{B} = \nabla \phi`
in the curvilinear coordinates {math}`(x, y, s)` with the scalar potential
```{math}
\begin{aligned}
  \phi(x, y, s) &= \sum_{i=0}^\infty \phi_i(x, s) \, \frac{y^i}{i!} \\
  \phi_0(x, s) &= \int^s \text{Bsol}(s') \, ds' + \sum_{N=0}^\infty \text{BsN}(s) \, \frac{x^{N+1}}{(N+1)!} \\
  \phi_1(x, s) &= \sum_{N=0}^\infty \text{BnN}(s) \, \frac{x^N}{N!} \\
  \phi_{i+2} &= -\frac{1}{1 + h x} \left( \frac{\partial}{\partial x} \left[ (1 + h x) \frac{\partial \phi_i}{\partial x} \right]
    + \frac{\partial}{\partial s} \left[ \frac{1}{1 + h x} \frac{\partial \phi_i}{\partial s} \right] \right)
\end{aligned}
```
The recursion makes {math}`\phi` satisfy Laplace's equation. For polynomial derivatives and
{math}`h = 0`, the series ends after a finite number of terms. Otherwise a program truncates it at
an order of its choosing.

```{footbibliography}
```
