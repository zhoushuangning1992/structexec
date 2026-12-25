# StructExec: A Benchmark for Executable Structural Analysis

StructExec：结构工程可执行评测基准

首版范围为面向空间桁架分析与结构决策的可执行评测。

首版包含 24 道中文程序题，分为几何建模、静力施工、非线性稳定、动力、反演和设计六个方向，每方向四道。每个题目目录含题面和一个公开输入。请先阅读 [统一运行协议](ENVIRONMENT.md) 和 [首测技术报告](TECHNICAL-REPORT.md)。

This release contains 24 executable tasks for spatial truss analysis and structural decision-making. The six areas are spatial modeling, statics and construction, nonlinear stability, dynamics, inverse problems, and engineering design. Each task directory includes a specification and one public input. The current levels were calibrated during development.

## 跑通公开样例 · Run the public example

在解压后的根目录运行下列命令。需 Python 3.12。这个示例只用标准库，无需 GPU、第三方库或 API 密钥。评分器只评 F-L3 的公开输入，正式隐藏成绩由五个独立输入计算。

Run from the extracted root with Python 3.12. The example uses only the standard library and evaluates the public F-L3 input.

```sh
bench="$(pwd)"
run_dir="$(mktemp -d)"
cp F-L3/input.json "$run_dir/input.json"
(cd "$run_dir" && python3 "$bench/example/solve_F_L3.py")
python3 score_example.py "$run_dir/answer.json"
```

预期输出为 `passed: true`，四项字段均通过。公开示例的解析程序专用于这一个平直通道算例。

Expected result is `passed: true`, with four passing field checks. The analytic example is specific to the flat-corridor public fixture.

## 评测协议 · Evaluation protocol

候选程序读取当前目录的 `input.json`，输出 `answer.json`。模型先提交程序，可查看一次自己的公开运行结果，再保留原稿或修改一次。每题有五个独立评分输入，首稿每通过一例计 5 分，终稿每例 9 分，终稿全过另计 30 分。24 题等权。`requirements.txt` 记录原实验环境的直接依赖版本。

The candidate submits a Python program, receives one execution trace on the public input, and can keep or revise the program. Five private cases determine the score. Each first-submission pass earns 5 points, each final-submission pass earns 9, and passing all five in the final submission earns 30 more. Tasks have equal weight. The private test bank stays with the evaluator.

## 基线与引用 · Baselines and citation

`baseline.json` 含每题首稿、终稿、得分、模型标识和执行计数。发布版本 v0.1.0 对应内部开发卷 v9。引用时请注明版本。扩展题集宜与本版 24 题分别报告。

`baseline.json` provides per-task scores and call counts. Cite the release version v0.1.0 when using this artifact.

## License

The benchmark questions, documentation, and baseline data are released under
[CC BY 4.0](LICENSE-DATA). The scoring and example code are released under the
[MIT License](LICENSE-CODE).
