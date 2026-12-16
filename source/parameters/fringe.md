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
  fringe_at: BOTH_ENDS     # [enum] Where fringe is applied.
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
  BOTH_ENDS       # Default. Fringe at both ends.
  ENTRANCE_END    # Fringe at the entrance end only.
  EXIT_END        # Fringe at the exit end only.
  NO_END          # No fringe at either end.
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
  multipole fields is given by the [hard edge multipole map](#s:fringe.hard.mult).
  For a `Bend`, and for the other fields of any element, how accurately the kick is computed is
  left to the program.

  With `NONE`, there is no fringe effect. The resulting field does not satisfy Maxwell's
  equations at the element ends, but this is how many programs model elements and so
  `NONE` is useful for comparisons.

  `LINEAR` and `HWANG_LEE` are thin maps for the fringe of a bend, applied at each end in place
  of `HARD_EDGE`. `FIELD_DERIVATIVES` instead describes the field through a fringe region of
  finite length.

For comparison with Bmad, the Bmad `fringe_type` settings that have a `FringeP` equivalent are:

| Bmad `fringe_type` | Element | `FringeP` `model` |
|---|---|---|
| `none` | All | `NONE` |
| `basic_bend` | Bend | `HWANG_LEE` |
| `hard_edge_only` | Bend | `HWANG_LEE` with `edge1_int` and `edge2_int` zero |
| `linear_edge` | Bend | `LINEAR` |
| `full` | Bend | `HARD_EDGE` |
| `hard_edge_only` | Other | `HARD_EDGE` |

### Model descriptions

The equations for the models are in the [Fringe Field Maps](#s:fringe.maps) chapter.

- **HARD_EDGE**

  For an element other than a `Bend`, the kick from the magnetic multipole fields is given by
  the [hard edge multipole map](#s:fringe.hard.mult).
%
- **LINEAR**

  The linear dipole fringe kick of MAD. See the [linear dipole map](#s:fringe.linear).
%
- **HWANG_LEE**

  The second order dipole fringe map Bmad uses for a `Bend` with Bmad's default `fringe_type` of
  `basic_bend`. See the [Hwang and Lee dipole map](#s:fringe.hwang.lee). Only the dipole and
  normal quadrupole fields have a fringe kick with this model. All other fields of the
  element, including skew components, higher order multipoles, and electric multipoles, have
  none.
%
- **FIELD_DERIVATIVES**

  With the `FIELD_DERIVATIVES` model, the magnetic field in a fringe region around an end is
  given by its derivatives on the reference curve as functions of {math}`s`. The field off the
  reference curve follows from Maxwell's equations as given in the
  [Field from On-Axis Derivatives](#s:fringe.field.derivatives) section. This is the description
  used by Xsuite.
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
