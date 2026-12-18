import torch.nn as nn


class ResidualBlock(nn.Module):
  def __init__(self, in_channels, out_channels, stride):
    super().__init__()

    # create projection layer only when input channels != output channels
    if in_channels != out_channels:
      self.projection = nn.Sequential(
        nn.Conv2d(in_channels=in_channels, out_channels=out_channels, kernel_size=1, stride=2, padding=0, bias=False),
        nn.BatchNorm2d(out_channels)
        )
    else:
      self.projection = nn.Identity()

    self.residual_block = nn.Sequential(
      nn.Conv2d(in_channels=in_channels, out_channels=out_channels, kernel_size=3, stride=stride, padding=1, bias=False),
      nn.BatchNorm2d(out_channels),
      nn.ReLU(),
      nn.Conv2d(in_channels=out_channels, out_channels=out_channels, kernel_size=3, stride=1, padding=1, bias=False),
      nn.BatchNorm2d(out_channels)
      )

    self.relu = nn.ReLU()

  def forward(self, x):
    x = self.relu(self.residual_block(x) + self.projection(x))
    return x




class ResidualStage(nn.Module):
  def __init__(self, in_channels, out_channels, stride):
    super().__init__()

    self.residual_stage = nn.Sequential(
        ResidualBlock(in_channels=in_channels, out_channels=out_channels, stride=stride),
        ResidualBlock(in_channels=out_channels, out_channels=out_channels, stride=1)
    )

  def forward(self, x):
    x = self.residual_stage(x)
    return x




class ResNet18(nn.Module):
  def __init__(self): # suggestion - also pass in_channels, num_classes
    super().__init__()

    # stem layer
    self.stem = nn.Sequential(
        nn.Conv2d(in_channels=3, out_channels=64, kernel_size=3, stride=1, padding=1, bias=False),
        nn.BatchNorm2d(64),
        nn.ReLU()
    )

    # Residual network
    self.resnet = nn.Sequential(
        ResidualStage(in_channels=64, out_channels=64, stride=1),
        ResidualStage(in_channels=64, out_channels=128, stride=2),
        ResidualStage(in_channels=128, out_channels=256, stride=2),
        ResidualStage(in_channels=256, out_channels=512, stride=2)
    )

    # global average pooling with target output size is 1x1
    self.avg_pool = nn.AdaptiveAvgPool2d(1)

    # flattening layer
    self.flatten = nn.Flatten()

    # Fc layer
    self.fc = nn.Linear(in_features=512, out_features=10)



  def forward(self, x):
    x = self.stem(x)
    x = self.resnet(x)
    x = self.avg_pool(x)
    x = self.flatten(x)
    x = self.fc(x)
    return x

