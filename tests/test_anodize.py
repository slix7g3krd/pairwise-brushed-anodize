import pytest
import graphics.anodize as mod

CASES = [
    ("ano_tangent_handedness", (1,)),
    ("ano_oxide_thickness", (1,)),
    ("ano_normal_lod", (1,)),
    ("ano_specular_aa", (1,)),
    ("ano_env_reflection", (1,)),
    ("ano_upload_generation", (1,)),
    ("ano_material_graph", (1,)),
    ("load_anodize", (1,)),
    ("build_anodize", (1,)),
    ("shade_anodize", (1,)),
    ("validate_anodize", (1,)),
    ("metrics_anodize", (1,)),
    ("audit_anodize", (1,)),
    ("fallback_anodize", (1,)),
    ("determinism_anodize", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
