(s:plasma.params)=
## PlasmaP: Plasma Parameters

The `PlasmaP` parameter group describes the gas and plasma of a [`Plasma`](#s:plasma) element.

The components of this group and their defaults are:
```{code} yaml
PlasmaP:
  electron_density: null      # [1/m^3] Free electron density. See below.
  electron_temperature: 0     # [eV] Initial electron temperature.
  profile: null               # [struct] Longitudinal density profile.
  parabolic_coefficient: 0    # [1/m^2] Transverse parabolic density coefficient.
  species: []                 # [list] Ion and neutral gas species. See below.
  wakefield_model: null       # [enum] Wakefield model. See below.
  dE_ref: 0                   # [eV] Change in reference energy.
```

The reference energy at the downstream end of the `Plasma` element will be `E_tot_ref + dE_ref`
where `E_tot_ref` is the upstream reference energy.

### Density

The free electron density {math}`n_e` at a point {math}`(x, y, z)` in the element is
```{math}
:label: plasmadensity
n_e(x, y, z) = n_{e0} \, g(z) \left[ 1 + a \, (x^2 + y^2) \right]
```
where {math}`n_{e0}` is `electron_density`, {math}`g(z)` is the longitudinal profile given by
`profile`, {math}`a` is `parabolic_coefficient`, {math}`(x, y)` is the transverse position in body
coordinates, and {math}`z` is the longitudinal position measured along the reference curve from
the [entrance end](#s:ent.exi) of the element. With `profile` not set, {math}`g(z)` is unity over
the length of the element and zero outside, so the plasma is uniform and hard edged.

The `profile` component is a `profile` structure as defined in
[](#s:field.profile.components), without the `order` component. Here the profile multiplies a
density instead of a field. For example, a `TANH` profile gives a plasma with smooth up and down
ramps, and a `TABLE` profile gives a density measured or computed along the element. A ramp by
itself, as a separate stage, is a `Plasma` element whose profile describes only the ramp.

A positive `parabolic_coefficient` describes a plasma channel, with the density rising away from the
axis, as used for guiding a laser pulse. With `parabolic_coefficient` zero, the density does not
depend on the transverse position.

### Species

The `species` list gives the gas and plasma species that make up the element, and is needed when
the ions or ionization are to be modeled. Each entry in the list is a dict:
```{code} yaml
species:
  - name: ""              # [species] Species name, with charge state. Must be set.
    density: null         # [1/m^3] Number density. Must be set.
    temperature: 0        # [eV] Initial temperature.
    profile: null         # [struct] Longitudinal profile of this species.
```
- `name` is an atom or molecule written as given in [](#c:species), including its initial charge
  state. For example, `"H+"` is a hydrogen ion, `"N+5"` is a nitrogen ion with five electrons
  removed, and `"N2"` is neutral molecular nitrogen. More than one entry may have the same atom or
  molecule with different charge states.
- `density` is the number density {math}`n_{0}` of the species at {math}`g = 1`. The density of
  the species at a point is given by Eq. [](#plasmadensity) with {math}`n_{e0}` replaced by
  {math}`n_{0}`, and {math}`g(z)` given by the `profile` of the entry.
- `temperature` is the initial temperature of the species.
- `profile` is a `profile` structure, as for the `profile` of `PlasmaP`. If not set, the `profile`
  of `PlasmaP` is used. A species with its own profile is used, for example, for a dopant gas that
  fills only part of the element, as in ionization injection.

If `electron_density` is not set, the plasma is taken to be quasi-neutral: the free electron
density at each point is the sum, over the entries of `species`, of the charge state times the
density of the species at that point, and the `profile` of `PlasmaP` is not used for the electrons.
If `electron_density` is set, the free electron density is given by Eq. [](#plasmadensity)
whatever the species are, which allows a plasma that is not quasi-neutral.
If `species` is empty, `electron_density` must be set.

### Wakefield model

The `wakefield_model` component gives the level of physics with which the plasma is to be
modeled. Possible settings are:
```{code} yaml
FOCUSING        # Transverse focusing of the ion column only. No longitudinal wake.
LINEAR          # Linear plasma wakefield theory.
BLOWOUT         # Nonlinear (blowout or bubble) regime with a fully evacuated ion column.
QUASISTATIC     # Quasi-static particle or fluid model of the plasma response.
ELECTROMAGNETIC # Full electromagnetic model of the plasma, such as particle-in-cell.
```
If `wakefield_model` is not set, a program uses its own choice of model.
Since PALS does not define how tracking is done, `wakefield_model` states the intent of the lattice
designer. A program may use a more detailed model than the one given.

### Examples

A uniform, hard edged plasma with a given electron density:
```{code} yaml
PlasmaP:
  electron_density: 1.0e23
  wakefield_model: BLOWOUT
```

A plasma with 1 mm long `TANH` ramps at both ends, in a channel:
```{code} yaml
PlasmaP:
  electron_density: 1.0e23
  parabolic_coefficient: 1.0e8
  profile:
    function: TANH
    entrance:
      z_edge: 3.0e-3
      C: [1.0e-3]
    exit:
      z_edge: -3.0e-3
      C: [1.0e-3]
```

Ionization injection: pre-ionized hydrogen, with neutral nitrogen in the first 2 mm only.
The free electron density follows from the hydrogen ions by quasi-neutrality:
```{code} yaml
PlasmaP:
  species:
    - name: "H+"
      density: 1.0e24
    - name: "N2"
      density: 1.0e22
      profile:
        function: HARD_EDGE
        exit:
          z_edge: -8.0e-3     # In a 10 mm long element, the nitrogen ends 2 mm from the entrance.
```
