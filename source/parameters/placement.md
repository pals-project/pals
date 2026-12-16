%---------------------------------------------------------------------------------------------------
(s:placement.params)=
## PlacementP: Longitudinal Placement Parameters

The `PlacementP` parameter group records the longitudinal position of an element in a `Branch`
relative to another element in the same branch, called the base element.
The components of this group have the same names and meanings as the components of the
[`placement`](#s:placement) construct of a line item:
```{code} yaml
PlacementP:
  base_item: ""           # [string] Base element. Default is the preceding element in the branch.
  from_point: EXIT_END    # [switch] Reference point on the base element.
  to_point: ENTRANCE_END  # [switch] Reference point on this element.
  offset: 0               # [m] Longitudinal distance from the from_point to the to_point.
```
`PlacementP` is an [output](#s:io.params) parameter group. It is set by the parser during
[branch expansion](#s:branch.expand) to record the result of [line item placement](#s:placement)
and [superposition](#s:superposition).
Any element that has an `s_position` may have a `PlacementP` group. The group is not listed in the
[element kind](#c:ele.kinds) definitions.
A `PlacementP` group, or any component of it, need only be present when it differs from the default.
Thus an element with no `PlacementP` group is placed with its entrance end at the exit end of the
preceding element in the branch.

The values of `from_point` and `to_point` can be `ENTRANCE_END`, `CENTER`, or `EXIT_END`.
`ZERO_POINT` is not used since a `PlacementP` group always relates two elements.
When a line item placement involves a subline, as the item being placed or as the
`placement.base_item`, the parser converts it into the equivalent placement between elements.

The base element must be in the same branch as the element. It may be before or after the element
in the branch list, but the positions of the elements must be computable.
That is, the chain of base elements may not be circular.
How a parser refers to the base element in memory is not mandated. When a `PlacementP` group is written
to a file, `base_item` is the index form of a [qualified name](#s:qualified.names),
`{branch-name}>>{index}`, giving the index of the base element in the expanded branch.

As with the `placement` construct, a positive `offset` moves the element downstream
in a region where the elements are not directionally reversed and upstream where they are.

The {math}`s`-position of each element is computed from the `PlacementP` groups and the lengths of
the elements. If the length of an element is changed after branch expansion
(for example, by a `set` in the `post_expansion` list or by a `Controller`), the `PlacementP`
groups are not changed. Each element keeps its `offset` from its reference point on its base element,
and the {math}`s`-positions of the elements are recomputed.

For example, a `Marker` element superimposed at the center of a `Quadrupole` named `q1` that is the
twelfth element of branch `ring` has:
```{code} yaml
PlacementP:
  base_item: ring>>12
  from_point: CENTER
```
If the length of `q1` is later changed, the `Marker` remains at the center of `q1`.
The element following `q1` keeps `q1` as its base element, so it remains abutting `q1` and is not
affected by the `Marker`.

