import torch
import torch.nn as nn
import torch.optim as optim

class MetaAnomalyDetector(nn.Module):
    def __init__(self, input_size=10):
        super().__init__()
        self.fc1 = nn.Linear(input_size, 64)
        self.fc2 = nn.Linear(64, 1)
        
    def forward(self, x):
        x = torch.sigmoid(self.fc1(x))
        return torch.sigmoid(self.fc2(x))
    
def meta_adapt(model, support_data, support_labels, lr=0.01, steps=5):
    optimizer = optim.SGD(model.parameters(), lr=lr)
    loss_fn = nn.BCELoss()
    for _ in range(steps):
        preds = model(support_data)
        loss = loss_fn(preds, support_labels)
        optimizer.zero_grad()
        loss.backward()
        optimizer.step()
        
#Detect anomaly in updated in federated update
model = MetaAnomalyDetector()
#Train/adapt with support set (normal data)
support_data = torch.rand(10, 10) # placeholder
support_labels = torch.zeros(10, 1)
meta_adapt(model, support_data, support_labels)

test_input = torch.rand(1, 10) #suspicious update
fas_score = model(test_input).item()
if fas_score > 0.7:
    print(f"Anomaly detected (FAS: {fas_score:.2f})! Trigger mitigation.")
    