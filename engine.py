def calculate_dif(d, i, f):
    return round((d * 0.4) + (i * 0.4) + (f * 0.2), 2)


def get_fidelity(score):
    if score >= 4:
        return "High Fidelity (Simulation / Scenario-based)"
    elif score >= 2.5:
        return "Medium Fidelity (Interactive / Blended)"
    else:
        return "Low Fidelity (Digital / Informational)"


def get_recommendation(skill_type):
    mapping = {
        "Psychomotor": "VR / Simulation / Demonstration",
        "Decision Making": "Branching Scenarios / Wargaming",
        "Procedural": "H5P / Guided Walkthroughs",
        "Cognitive": "Case Studies / eLearning",
        "Declarative": "Infographics / Microlearning"
    }
    return mapping.get(skill_type, "eLearning")


def get_risk_statement(risk):
    if risk in ["High", "Critical"]:
        return "Formal training intervention required (DSAT compliant)."
    return "Non-training interventions should be considered first."


def evaluate_module_status(lessons):
    complete = sum(1 for l in lessons if l["status"] == "Complete")
    total = len(lessons)

    if complete == total:
        return "Complete"
    elif complete == 0:
        return "Not Started"
    else:
        return "In Progress"