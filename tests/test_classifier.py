from local_model_tracker.classifier import classify


def test_classifies_deployment_topics():
    topics = classify("Run a GGUF quant with llama.cpp on an RTX GPU using Docker")
    assert {"quantization", "runtime", "hardware", "deployment"} <= set(topics)


def test_returns_other_for_unmatched_text():
    assert classify("A general community discussion") == ["other"]


def test_classifies_frontier_research_and_agents():
    topics = classify("New arXiv reasoning paper adds tool use to a coding agent")
    assert {"research", "agents and coding"} <= set(topics)
