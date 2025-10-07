import torch
import argparse
import numpy as np

from models.yolo import Detect, Model
from models.experimental import Ensemble

# from brevitas.export.onnx.finn.manager import FINNManager
# from qonnx.core.modelwrapper import ModelWrapper
from brevitas.export import export_qonnx
from qonnx.util.cleanup import cleanup as qonnx_cleanup


def main():
    parser = argparse.ArgumentParser(description="FINN ONNX export")
    parser.add_argument(
        "-w",
        "--weights",
        type=str,
        help="Model weights",
        required=False,
    )
    parser.add_argument(
        "--cfg",
        type=str,
        help="configuration",
        required=True,
    )
    parser.add_argument(
        "--output",
        type=str,
        help="output file",
        required=True,
        default="out.onnx"
    )
    args = parser.parse_args()

    device = "cpu"
    ### Create Ensemble ###
    model = Ensemble()
    
    if args.weights is not None :
        ### Load weights ###
        ckpt = torch.load(args.weights, map_location=device)
        ### Load state dict ###
        model_state_dict = ckpt["model_state_dict"]
        ### Detection model ###
        detection = Model(cfg=args.cfg, ch=3, nc=3)
        detection.load_state_dict(model_state_dict)
        detection.to(device)
        model.append(detection)
    else:
        detection = Model(cfg=args.cfg, ch=3, nc=3)
        model.append(detection)
    
    model.eval()

    ## QONNX export ##

    dummy = torch.randn(1, 3, 480, 640)
    export_qonnx(model, dummy, export_path=args.output, export_params=True)


if __name__ == "__main__":
    main()
