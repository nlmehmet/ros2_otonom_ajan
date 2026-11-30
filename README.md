# ROS 2 / CAD / UI agent experiments

[![Offline notebook checks](https://github.com/nlmehmet/ros2_otonom_ajan/actions/workflows/notebook-structure.yml/badge.svg?branch=main)](https://github.com/nlmehmet/ros2_otonom_ajan/actions/workflows/notebook-structure.yml)

[Verified development CI](https://github.com/nlmehmet/ros2_otonom_ajan/actions/runs/46383474421) · Current main status is shown by the badge.

Educational Google Colab notebook demonstrating role-specific LLM prompts and
a sequential handoff between CAD and ROS 2 roles. This repository is not a
deployable autonomous robot, tested navigation stack, or verified CAD assembly.

## Contents

- `ros2_otonom_ajan.ipynb`: Python notebook with prompt profiles for ROS 2,
  Autodesk Inventor CAD automation and Tkinter UI, Gemini API examples,
  and a CAD-to-ROS text handoff.
- Notebook outputs are archived text responses, not evidence that the generated
  code compiled, simulated, controlled hardware, or produced valid CAD.
- The notebook uses Colab Secrets (`GEMINI_API_KEY`). Never commit API keys.
  External model calls can incur costs. Review generated code before use;
  do not execute model output automatically.

## Workflow concept

```mermaid
flowchart LR
    A["User educational request"] --> B["Role-specific CAD text prompt"]
    B --> C["ROS 2 text handoff"]
    C --> D["Archived response for review"]
```

This is a text-only educational workflow diagram, not a screenshot or runtime demonstration.

## Offline check

```sh
python3 -m unittest discover -s tests -v
```

This checks the notebook JSON structure and documented role files without
executing cells, calling APIs, or actuating hardware. Live API and generated
software acceptance remain separate. Use the notebook only for benign
educational examples; simulation and physical safety checks are separate gates.
