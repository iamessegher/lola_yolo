# <img width="154" height="78" alt="leasard_logo_LowRes" src="https://github.com/user-attachments/assets/167b1981-1a0d-48fb-86ae-f634b9d182aa" /> Lola YOLO - Low-Latency Object Detection for Search-and-Rescue Drones

---

## 📄 [SSRR'25] Towards Low-Latency Object Detection on Board Reactive Search-and-Rescue Drones

### 🔍 Abstract
_(To be added soon)_

### 📚 Paper
👉 [Read the Paper](https://your-paper-url.com)

---

## ⚙️ Installation Instructions

### 💻 Virtual Environment (Python 3.10 recommended)

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r lola_requirements.txt
```

---

## 🏋️ Training

Make sure to replace:
- `<DATASET>` with your dataset YAML name
- `<MODE>` with either `4bits`, `8bits`, or `float`

```bash
python train.py --data data/<DATASET>.yaml \
                --cfg models/lola_yolo_<MODE>.yaml \
                --weights '' \
                --batch-size 16 \
                --hyp data/hyps/hyp.scratch.p5.yaml \
                --cos-lr \
                --epochs 50 \
                --name train_test
```

---

## ✅ Validation & 🔍 Detection

### 🔎 Run detection on custom data

```bash
python quant_detect.py \
    --weights runs/train/<NAME_OF_TRAINING>/weights/best.pt \
    --cfg models/<MODEL>.yaml \
    --source <SOURCE_PATH>
```

### ✅ Run validation

```bash
python quant_val.py \
    --weights runs/train/<NAME_OF_TRAINING>/weights/best.pt \
    --data data/<DATASET>.yaml \
    --img 640
```

---

## 👨‍💻 Authors

- [Ismail AMESSEGHER](https://github.com/iamessegher),Arthur Gaudard,Kojo Nyamekye Anyinam-Boateng,[Hugo Le Blevec](https://github.com/hleblevec), Lionel Génevé, Florian Pouthier, Mathieu Léonardon, Hajer Fradi, Lucia Bergantin, Panagiotis Papadakis, Isabelle Fantoni, Jean-Philippe Diguet, Matthieu Arzel
