# Neural Network Architecture

This project uses a vision-based reinforcement learning policy trained in the AWS DeepRacer simulator.
The policy maps front-facing camera images directly to discrete steering and speed actions using a
convolutional neural network (CNN) trained with Proximal Policy Optimization (PPO).

---

## Observation Space

- Sensor: Front-facing monocular camera
- Preprocessing:
  - Grayscale conversion
  - Image normalization
- Input modality: Image-only (no LiDAR or state vectors)

The use of grayscale images reduces input dimensionality while preserving lane and track-edge features.

---

## Network Architecture

The policy network follows a **shallow convolutional architecture**, optimized for real-time inference:

### Convolutional Feature Extractor
| Layer | Filters | Kernel | Stride | Activation |
|------|--------|--------|--------|------------|
| Conv1 | 32 | 8×8 | 4 | ReLU |
| Conv2 | 64 | 4×4 | 2 | ReLU |
| Conv3 | 64 | 3×3 | 1 | ReLU |

These layers extract spatial features such as track boundaries, curvature, and lane position.

---

### Fully Connected Layers

- One dense layer with 512 units (ReLU)
- Acts as a shared feature embedding for both policy and value estimation

---

## Policy and Value Heads

The network branches into two output heads:

- **Policy head**
  - Outputs a categorical distribution over 10 discrete actions
  - Each action corresponds to a steering-angle and speed pair

- **Value head**
  - Estimates the state value V(s)
  - Used for advantage estimation in PPO

This actor–critic design enables stable policy optimization.

---

## Design Rationale

- Shallow CNNs are sufficient for lane-following tasks
- Discrete action space simplifies policy learning
- Shared backbone improves sample efficiency
- Architecture balances performance and real-time constraints

---

## Limitations and Future Work

- Limited perception range due to monocular camera
- Discrete action space restricts fine-grained control
- Future work could explore:
  - Continuous action spaces
  - Deeper CNNs or ResNet-style backbones
  - Temporal models (frame stacking or recurrent layers)
