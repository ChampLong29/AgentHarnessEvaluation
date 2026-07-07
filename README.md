# Agent Harness Evaluation Framework

一个工程化的Agent评估框架，支持多种主流Benchmark的集成与轨迹评估。

## 特性

- 🎯 **模块化设计**：支持多种Benchmark适配器（SWE-bench、AgentBench、WebArena）
- 📊 **多维度评估**：准确率、效率、轨迹质量等多项指标
- 🔧 **Harness架构**：信息层、执行层、反馈层三层隔离
- 📈 **可视化分析**：丰富的结果可视化工具
- 🧪 **完整测试**：单元测试覆盖核心功能

## 快速开始

### 1. 安装依赖

bash
pip install -r requirements.txt
# 或使用开发模式安装
pip install -e .


### 2. 下载Benchmark数据（可选）

bash
# 下载SWE-bench Lite（轻量级版本）
bash scripts/download_benchmarks.sh swebench-lite

# 下载AgentBench示例数据
bash scripts/download_benchmarks.sh agentbench-sample


### 3. 运行评估

bash
# 使用示例数据运行评估
python scripts/run_evaluation.py --config config/benchmarks.yaml --benchmark sample

# 运行SWE-bench评估（需先下载数据）
python scripts/run_evaluation.py --benchmark swebench --max-workers 4

# 分析评估结果
python scripts/analyze_results.py --input outputs/latest_results.json


## 项目结构


agent_harness_evaluation/
├── config/              # 配置文件
├── src/                 # 源代码
│   ├── core/           # 核心模块（轨迹、评估器、Harness）
│   ├── benchmarks/     # Benchmark适配器
│   ├── metrics/        # 评估指标
│   └── utils/          # 工具函数
├── scripts/            # 可执行脚本
├── data/               # 数据目录
├── tests/              # 测试代码
└── outputs/            # 评估结果


## Benchmark集成指南

### SWE-bench


from src.benchmarks.swebench_adapter import SWEBenchAdapter

adapter = SWEBenchAdapter(data_path="data/swebench")
results = adapter.evaluate(predictions_path="predictions.jsonl")


### AgentBench


from src.benchmarks.agentbench_adapter import AgentBenchAdapter

adapter = AgentBenchAdapter(task_type="os")
results = adapter.evaluate(agent_responses="responses.json")


### WebArena


from src.benchmarks.webarena_adapter import WebArenaAdapter

adapter = WebArenaAdapter(sites_config="config/webarena_sites.yaml")
results = adapter.evaluate(trajectories="trajectories.json")


## 核心概念

### 轨迹（Trajectory）

轨迹是Agent执行任务的完整记录，包含：
- 推理步骤（Reasoning）
- 动作执行（Action）
- 环境观测（Observation）

### Harness三层架构

1. **信息层**：工具授权、API访问控制
2. **执行层**：沙箱环境、资源限制
3. **反馈层**：异常监控、循环检测

### 评估指标

- **准确率**：任务完成的正确性
- **效率**：工具调用次数、执行时间
- **轨迹质量**：推理连贯性、错误恢复能力

## 开发指南

### 添加新的Benchmark适配器

1. 继承`src/benchmarks/base.py`中的`BenchmarkAdapter`基类
2. 实现`load_data()`、`evaluate()`、`format_results()`方法
3. 在`config/benchmarks.yaml`中添加配置

### 添加新的评估指标

1. 在`src/metrics/`目录下创建新模块
2. 实现指标计算逻辑
3. 在`src/core/evaluator.py`中注册指标

## 引用

如果本项目对您的研究有帮助，请引用：

bibtex
@misc{agent_harness_eval_2026,
  title={Agent Harness Evaluation Framework},
  author={WanzhouLong},
  year={2026},
  howpublished={\url{https://github.com/yourusername/agent_harness_evaluation}}
}


## 许可证

MIT License
