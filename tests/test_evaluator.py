from evaluator import evaluate

def test_sample_cases():
    samples = [
        ("MD-11", 48123, "", "yes", "not applicable"),
        ("A320-232", 6789, "mod 24591 (production)", "no", "no"),
        ("A321-112", 364, "mod 24977 (production)", "no", "no")
    ]

    for model, msn, mods, faa, easa in samples:
        res = evaluate({"model":model,"msn":msn,"mods":mods})
        assert res["FAA-2025-23-53"] == faa
        assert res["EASA-2025-0254R1"] == easa
