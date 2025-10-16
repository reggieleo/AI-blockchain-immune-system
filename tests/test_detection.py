import pytest
from ai_components.anomaly_detection.detect import MetaAnomalyDetector, meta_adapt

def test_anomaly_detection():
    model = MetaAnomalyDetector()
    support_data = torch.rand(5, 10)
    support_labels = torch.zeros(5, 1)
    meta_adapt(model, support_data, support_labels)
    assert model(torch.rand(1, 10)).item() < 0.5 #normal data low score
    