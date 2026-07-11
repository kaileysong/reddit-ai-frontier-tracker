from local_model_tracker.classifier import classify


def test_classifies_deployment_topics():
    topics = classify("Run a GGUF quant with llama.cpp on an RTX GPU using Docker")
    assert {"quantization", "runtime", "hardware", "deployment"} <= set(topics)


def test_returns_other_for_unmatched_text():
    assert classify("A general community discussion") == ["other"]

