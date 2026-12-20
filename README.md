<p align="center">
  <img src="assets/logo_lpap_v1.svg" alt="LPAP - Label Flipping Attack Project" width="50%">
</p>

<p align="center">
  Studying how flipped training labels hurt machine learning models, and how to defend against it.
</p>

<p align="center">
  <img alt="Python v3.12" src="https://img.shields.io/badge/python-v3.12-3776AB?logo=python&logoColor=white">
  <img alt="Jupyter Book" src="https://img.shields.io/badge/jupyter-book-E46E2E?logo=jupyter&logoColor=white">
  <img alt="scikit-learn v1.9.1" src="https://img.shields.io/badge/scikit--learn-v1.9.1-F7931E?logo=scikitlearn&logoColor=white">
  <img alt="pandas v3.12" src="https://img.shields.io/badge/pandas-v3.12-150458?logo=pandas&logoColor=white">
  <img alt="Matplotlib 3.9.0" src="https://img.shields.io/badge/Matplotlib-3.9.0-77D03A?logo=python&logoColor=white">
  <img alt="NumPy v2.5.3" src="https://img.shields.io/badge/NumPy-v2.5.3-013243?logo=numpy&logoColor=white">
</p>

<p align="center">
  <img alt="Managed with uv" src="https://img.shields.io/badge/managed%20with-uv-DE5FE9">
  <img alt="Status: idea" src="https://img.shields.io/badge/status-idea-lightgrey">
  <img alt="Purpose: research" src="https://img.shields.io/badge/purpose-research-informational">
  <img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-green">
</p>

> **Status: idea.** This repository is at its very beginning, and there is no code yet.

## About

In a **label flipping attack**, an attacker changes the labels of some training samples to wrong ones, so a
model trained on that data learns the wrong thing. It is a simple form of *data poisoning*, and it can quietly
lower a model's accuracy or push it to make specific mistakes.

LPAP is an academic research project that:

1. **analyzes the impact** of label flipping on machine learning models, and
2. **studies defenses** that help protect models against it.

## Scope

- **Models:** random forest, decision tree, and support vector machine (SVM)
- **Attacks:** random and targeted label flipping
- **Defenses:** to be decided later
- **Tooling:** Python 3.12, [scikit-learn](https://scikit-learn.org), pandas, NumPy, Matplotlib, and Jupyter, managed with [uv](https://docs.astral.sh/uv/)

## Responsible use

LPAP exists to **understand and defend against** label flipping, not to harm real systems. Please use it only
on data and models you own or have clear permission to test, and for research, education, and defense.

## Contributing, conduct, and security

- [Contributing](CONTRIBUTING.md)
- [Code of Conduct](CODE_OF_CONDUCT.md)
- [Security Policy](SECURITY.md)

## License

Released under the [MIT License](LICENSE). Copyright (c) 2026 KaAsha Hua.