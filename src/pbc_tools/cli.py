#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Command-line entry point: generate periodic boundary conditions for an Abaqus mesh.

After ``pip install -e .``:
    pbc-generate --input mesh.inp --output out/ --instance Part-1-1

Without installing (from the repository root):
    PYTHONPATH=src python3 -m pbc_tools.cli --input mesh.inp
"""

import argparse

from .config import PBCConfig
from .pipeline import run_pbc_pipeline


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="pbc-generate",
        description="Generate Abaqus *Equation periodic boundary conditions for a cuboid RVE mesh.",
    )
    parser.add_argument("--input", "-i", required=True,
                        help="Abaqus input file (.inp) that holds the mesh")
    parser.add_argument("--output", "-o", default="pbc_output",
                        help="output directory (default: pbc_output/)")
    parser.add_argument("--instance", default="Part-1-1",
                        help="name of the Abaqus instance the node sets refer to (default: Part-1-1)")
    args = parser.parse_args()

    run_pbc_pipeline(PBCConfig(
        inp_path=args.input,
        output_dir=args.output,
        instance_name=args.instance,
    ))


if __name__ == "__main__":
    main()
