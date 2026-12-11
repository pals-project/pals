%---------------------------------------------------------------------------------------------------
(s:solenoid.params)=
## SolenoidP: Solenoid Parameters

The `SolenoidP` parameter group describes a magnetic solenoid. 

The components of `SolenoidP` are:
```{code} yaml
SolenoidP:
  Ksol:     # [1/m] Normalized solenoid strength.
  Bsol:     # [T] Solenoid field.
  profile:  # [struct] Longitudinal profile of the field.
```
The conversion between the field and normalized components is
```{math}
  Ksol = \frac{q}{P_0} \, Bsol
```
with {math}`q` being the charge of the reference particle and {math}`P_0` being the 
reference momentum.

The field of a solenoid is longitudinally uniform and hard edged unless the optional `profile`
component is given. The `profile` component is a single `profile` structure of the form described
in the [Longitudinal Profiles](#s:mag.mult.profiles) section of `MagneticMultipoleP`, without the
`order` component. With a profile, the longitudinal field on the reference curve is
{math}`g(z) \, B_{sol}`, with {math}`g(z)` the profile function. Example:
```{code} yaml
sol1:
  kind: Solenoid
  length: 0.8
  SolenoidP:
    Bsol: 2.0
    profile:
      function: ENGE
      entrance:
        C: [0, 6.0]
      exit:
        C: [0, 6.0]
```

```{note}
As for a multipole, a profile does not satisfy Maxwell's equations. A longitudinal field that
varies with {math}`z` implies a radial field, to lowest order
{math}`B_r = -\frac{r}{2} \, g'(z) \, B_{sol}`, that the profile does not include, and a
simulation program may add it. Where the neglected components matter, use the
[`FieldP`](#s:field.params) group with the [`GENERALIZED_GRADIENT`](#s:field.future)
representation instead.
```
