# StructExec: A Benchmark for Executable Structural Analysis

StructExec：结构分析可执行评测基准

**Can an AI model turn a structural engineering problem into a program that works across different cases?** StructExec v0.1.0 covers spatial truss analysis and structural decision-making in 24 tasks across six areas: modeling, statics and construction, nonlinear stability, dynamics, inverse problems, and design.

[Download v0.1.0](https://github.com/zhoushuangning1992/structexec/releases/tag/v0.1.0) · [L1 task](A-L1/task.md) · [L4 task](C-L4/task.md) · [Quick start](#quick-start--快速运行) · [Evaluation protocol](EVALUATION-PROTOCOL.md) · [Pilot results](TECHNICAL-REPORT.md)

## Task gallery · 题目示例

![Two candidate space frame geometries from A-L1, with fixed control nodes and probe forces](assets/a-l1-space-frame.png)

**A-L1 · Reconstruct a space frame.** The three fixed control nodes are known, but the coordinates of nodes 3–5 are missing. Distances locate each missing node on either side of the control plane. The figure shows two of the geometric possibilities. The task asks which assemblies fit measured displacements under a probe load, then which beam ends see the largest bending moment under a separate service load. The drawing connects node centers for clarity. The task also models rigid offsets and connection flexibility.

**A-L1 · 用不完整测量记录复核空间梁架。** 已知三个固定节点，另外三个节点各有两个可能位置。图中画出两种候选几何。给结构施加试探荷载后，要用实测位移筛选出相容的装配，再换一个使用工况找出弯矩最大的梁端。[查看题面](A-L1/task.md) · [公开输入](A-L1/input.json)

### L4 example · 高难度网壳失稳分析

![A shallow triangular shell with vertical guides, rim members, fixed anchors, and vertical loads](assets/c-l4-shallow-shell.png)

**C-L4 · Find all critical states of a shallow shell.** Three active nodes move only along vertical guides. Each node is tied to fixed anchors by tensile or compressive spokes, and the three active nodes are connected by rim members. The program must find every equilibrium state in a load window, identify loads where the tangent stiffness becomes singular, count the distinct singular configurations, and report how many equilibrium and stable configurations exist in each interval between critical loads. This is a finite-displacement equilibrium and bifurcation problem.

**C-L4 · 列出三角形网壳顶区的全部失稳状态。** 三个活动节点只能沿竖直导轨移动，节点由可拉压的辐条连接到固定锚点，活动节点之间再由边缘杆连接。程序要在给定荷载区间内找出全部平衡状态，识别切线刚度奇异的临界荷载，统计不同奇异位形，并报告每个临界荷载区间内的平衡位形数和稳定位形数。[查看题面](C-L4/task.md) · [公开输入](C-L4/input.json)


## Why this benchmark matters · 评测意义

Engineering workflows need results that can be recomputed when loads, inputs, or constraints change. StructExec runs the submitted Python program on separate cases and checks its outputs. It reports first and final submissions, so researchers can see both initial reliability and what a model repairs after one public run. In the pilot, models could identify a critical numerical quantity while missing part of the required solution set. That difference matters when the output is used to choose an engineering action.

工程分析经常需要随着荷载、输入和约束变化重新计算。StructExec 在独立工况下运行模型提交的程序，并记录首稿以及模型根据一次公开运行反馈修改后的终稿。首测中，模型有时能识别关键数值，却漏掉部分要求的解集。这类漏解会影响后续可选的方案，也说明了为什么要同时评估数值结果和解集完整性。

## Quick start · 快速运行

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

## Evaluation protocol · 评测协议

候选程序读取当前目录的 `input.json`，输出 `answer.json`。模型先提交程序，可查看一次自己的公开运行结果，再保留原稿或修改一次。每题有五个独立评分输入，首稿每通过一例计 5 分，终稿每例 9 分，终稿全过另计 30 分。24 题等权。`requirements.txt` 记录原实验环境的直接依赖版本。

The candidate submits a Python program, receives one execution trace on the public input, and can keep or revise the program. Five private cases determine the score. Each first-submission pass earns 5 points, each final-submission pass earns 9, and passing all five in the final submission earns 30 more. Tasks have equal weight. The private test bank stays with the evaluator.

## Baselines and citation · 基线与引用

`baseline.json` 含每题首稿、终稿、得分、模型标识和执行计数。发布版本 v0.1.0 对应内部开发卷 v9。引用时请注明版本。扩展题集宜与本版 24 题分别报告。

`baseline.json` provides per-task scores and call counts. Cite the release version v0.1.0 when using this artifact.

## License

The benchmark questions, documentation, and baseline data are released under
[CC BY 4.0](LICENSE-DATA). The scoring and example code are released under the
[MIT License](LICENSE-CODE).
