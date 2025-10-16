import torch
from torch.utils.data import DataLoader, TensorDataset

#Training loop for meta-model
data = torch.rand(100,10)
labels = torch.randint(0, 2, (100, 1)).float()
dataset = TensorDataset(data, labels)
loader = DataLoader(dataset, batch_size=32)

model = MetaAnomalyDetector()
optimizer = optim.Adam(model.parameters(), lr=0.001)
loss_fn = nn.BCELoss()

for epoch in range(10):
    for batch_data, batch_labels in loader:
        preds = model(batch_data)
        loss = loss_fn(preds, batch_labels)
        optimizer.zero_grad()
        loss.backward()
        optimizer.step()
    print(f"Epoch {epoch}: Loss {loss.item():4}")
torch.save(model.state_dict(), 'meta_detector.pth')