(s:rf.params)=
## RFP: RF Parameters

The components of this group and their defaults are:
```{code} yaml
RFP:
  frequency: null               # [Hz] RF frequency
  harmonic_number: null         # [unitless] RF frequency harmonic number
  voltage: 0                    # [V] RF voltage
  gradient: 0                   # [V/m] RF gradient
  phase: 0                      # [rad] RF phase
  multipass_phase: 0            # [rad] RF Phase added to multipass elements
  cavity_type: STANDING_WAVE    # [enum] Cavity type
  num_cells: null               # [-] Number of cavity cells
  zero_phase: ACCELERATING      # [enum] Sets what phase = 0 means.
  L_active: length              # [m] Active acceleration length.
  dE_ref: 0                     # [eV] Change in reference energy.
```
Either `frequency` or `harmonic_number` should be set but not both. The 
relationship between the two is `frequency = harmonic_number / t1_ref` where `t1_ref`
is the change in reference time from the beginning to the end of the branch.

The `L_active` length is the longitudinal length over which there is an RF field. The active
length can be different from the element `length` since `length` can include the entire RF vessel.
Especially with cryo-modules, `L_active` can be quite different from `length`. 
If not given, the value of `L_active` defaults to the value of `length`.

Either `voltage` or `gradient` should be set but not both. The two are related by the active length
`voltage = gradient * L_active`.

The `cavity_type` parameter sets the kind of cavity under consideration. Possible settings are:
```{code} yaml
STANDING_WAVE             # Default
TRAVELING_WAVE
``` 

The `zero_phase` parameter sets what zero `phase` is in reference to. Possible settings are:
```{code} yaml
ACCELERATING              # Default. Zero phase is the maximum accelerating phase.
BELOW_TRANSITION          # Zero phase is at the stable zero crossing for particles below transition.
ABOVE_TRANSITION          # Zero phase is at the stable zero crossing for particles above transition.
```

The RF phase `phase_RF`, in units of `radians`, at time `t` will be
```{code} yaml
phase_RF = 2*pi*t*frequency + phase + phi0
```
where `phi0` is a phase determined by the setting of `zero_phase`. 

The reference energy at the downstream end of the RF element will be `E_tot_ref + dE_ref`
where `E_tot_ref` is the upstream reference energy.

The `frequency`, `gradient`, `harmonic_number`, `L_active`, `multipass_phase`, `phase`, and `voltage`
parameters can have [errors](#s:error.params). These errors do not affect `dE_ref` or the reference time.
The errors of `frequency` and `harmonic_number` are related by `frequency = harmonic_number / t1_ref`
with `t1_ref` being the nominal change in reference time. Only one of these two errors should be set.

The actual values of `voltage`, `gradient`, and `L_active` satisfy `voltage = gradient * L_active`.
Only one of the `voltage` and `gradient` errors should be set. The actual value of the parameter whose
error is set, or, if neither error is set, of the parameter whose nominal value is set, is the
nominal value plus the error. The actual value of the other is calculated from the actual values
of the other two parameters. For example, if `gradient` is set and only `L_active` has an error,
the actual voltage is `gradient * (L_active + ErrorP.L_active)`.
