from techniques.registry import build_default_registry


def test_registry_contains_phase_1_techniques() -> None:
    registry = build_default_registry()

    assert registry.list_ids() == ["alternative_size", "duplet_square", "linking_x"]
    assert registry.get("linking_x").display_name == "Linking X Pattern"
