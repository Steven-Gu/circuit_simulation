# Circuit Simulation (Python)

This project is a lightweight **digital circuit simulator** written in Python, developed as part of a course project.  
It provides a minimal but extensible framework to represent and simulate logic circuits.

## Project Overview
The simulator is based on the idea of composing simple modules (wires, gates, circuits) into larger structures.  
It focuses on clarity and pedagogy rather than raw performance.

- **Modules (`modules/`)**  
  Core building blocks of the simulator: wires, logic gates (AND, OR, NOT, etc.), multiplexers, and the simulation engine.

- **Worksheet (`worksheet.py`)**  
  A small playground file to demonstrate and test the construction of circuits.

- **Tests (`tests/`)**  
  Unit tests covering basic gates, circuit composition, and simulation steps.

- **Report**  
  The PDF included in the repo (`rapport_Tianwen_...pdf`) documents the project, design choices, and results.

## Key Features
- Abstract representation of wires and signals
- Functional logic gates that can be connected to form larger circuits
- Step-based simulation model to propagate values
- Modular design for easy extension

## Educational Goal
The project aims to:
- Illustrate how digital circuits can be modeled in a high-level language
- Provide a foundation for experimenting with more complex components (sequential circuits, latches, flip-flops)
- Serve as a base for coursework in digital design and simulation

## Authors
- Tianwen Gu  
- Lehua Zhang  
- Hongfei Zhang
