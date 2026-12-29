"""Opt-in consumer checks for MolSysSuite #160 and the 0.29.7 source notice.

Run with the provider and consumer sources described in the receiving report.
The scale checks require the optional quantities backend.
"""

import molsysmt as msm
import numpy as np
import pint
import pytest
import pyunitwizard as puw

POLICIES = [
    ["nm", "ps", "elementary_charge"],
    ["pm", "fs", "coulomb"],
]


@pytest.mark.parametrize("units", POLICIES)
def test_charge_counts_across_pint_registries(units):
    first, second = pint.UnitRegistry(), pint.UnitRegistry()
    with puw.context(default_form="pint", default_parser="pint", standard_units=units):
        states = msm.ChemicalStates(n_atoms=3)
        states.append_state()
        msm.set(states, element="atom", formal_charge=[0, 0, 0])
        for index, registry in enumerate((first, second, None, second, first)):
            count = index + 1
            # The SI definition supplies the reference independently of the converter.
            values = np.array([-count, count]) * 1.602176634e-19
            charge = (
                puw.quantity(values, "coulomb")
                if registry is None
                else registry.Quantity(values, "coulomb")
            )
            msm.set(states, element="atom", selection=[2, 0], formal_charge=charge)
            assert msm.get(states, element="atom", formal_charge=True) == [
                count,
                0,
                -count,
            ]


@pytest.mark.parametrize("units", POLICIES)
@pytest.mark.parametrize("form", ["pint", "quantities"])
def test_scaled_coordinates_survive_the_consumer_boundary(units, form):
    from molsysmt.native import Structures

    expected_nm = np.array([[[2.0, -1.0, 0.25], [0.0, 0.5, 1.0]]])
    with puw.context(default_form="pint", default_parser="pint", standard_units=units):
        length = puw.quantity(expected_nm.copy(), "nm", form=form)
        # A round trip through the same translator can hide a lost scale.
        native_si = length.rescale("m") if form == "quantities" else length.to("m")
        np.testing.assert_allclose(
            native_si.magnitude, expected_nm * 1e-9, rtol=1e-12, atol=0
        )
        structures = Structures()
        structures.append(coordinates=length)
        recovered = msm.get(structures, coordinates=True)
        np.testing.assert_allclose(
            puw.get_value(recovered, to_unit="nm"), expected_nm, rtol=1e-12, atol=0
        )
