#!/usr/bin/env python3
"""主评估脚本"""
import argparse
import sys
from pathlib import Path
import json
from datetime import datetime

# 添加项目根目录到路径
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.core.trajectory import Trajectory
from src.core.evaluator import SimpleEvaluator
from src.core.harness import AgentHarness
from src.benchmarks.swebench_adapter import SWEBenchAdapter
from src.benchmarks.agentbench_adapter import AgentBenchAdapter
from src.benchmarks.webarena_adapter import WebArenaAdapter
from config.settings import OUTPUT_DIR, DATA_DIR


def load_sample_data():
    """加载示例数据"""
    sample_file = DATA_DIR / "sample" / "sample_trajectories.json"
    if not sample_file.exists():
        print(f"示例数据文件不存在: {sample_file}")
        return [], []
    
    with open(sample_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    trajectories = [Trajectory.from_dict(t) for t in data["trajectories"]]
    ground_truths = data["ground_truths"]
    
    return trajectories, ground_truths


def run_sample_evaluation(args):
    """运行示例评估"""
    print("\n=== 运行示例评估 ===")
    
    # 加载数据
    trajectories, ground_truths = load_sample_data()
    if not trajectories:
        print("无法加载示例数据")
        return
    
    print(f"加载了 {len(trajectories)} 条轨迹")
    
    # 初始化评估器
    evaluator = SimpleEvaluator()
    
    # 批量评估
    results = evaluator.batch_evaluate(trajectories, ground_truths)
    
    # 输出结果
    print("\n评估结果:")
    for result in results:
        print(f"\n任务 {result.task_id}:")
        print(f"  准确率: {result.accuracy:.2%}")
        print(f"  效率: {result.efficiency:.2%}")
        print(f"  轨迹质量: {result.trajectory_quality:.2%}")
        print(f"  总分: {result.overall_score:.2%}")
    
    # 保存结果
    output_file = OUTPUT_DIR / f"sample_results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    output_data = {
        "timestamp": datetime.now().isoformat(),
        "benchmark": "sample",
        "results": [r.to_dict() for r in results],
        "summary": {
            "total_tasks": len(results),
            "average_accuracy": sum(r.accuracy for r in results) / len(results),
            "average_efficiency": sum(r.efficiency for r in results) / len(results),
            "average_quality": sum(r.trajectory_quality for r in results) / len(results),
            "average_overall": sum(r.overall_score for r in results) / len(results)
        }
    }
    
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(output_data, f, indent=2, ensure_ascii=False)
    
    print(f"\n结果已保存到: {output_file}")


def run_swebench_evaluation(args):
    """运行SWE-bench评估"""
    print("\n=== SWE-bench 评估 ===")
    
    adapter = SWEBenchAdapter(
        data_path=DATA_DIR / "swebench",
        variant=args.variant
    )
    
    print(adapter.get_setup_instructions())
    
    if args.predictions_path:
        results = adapter.evaluate(
            predictions_path=Path(args.predictions_path),
            max_workers=args.max_workers
        )
        print("\n" + adapter.format_results(results))
    else:
        print("\n请提供 --predictions-path 参数")


def run_agentbench_evaluation(args):
    """运行AgentBench评估"""
    print("\n=== AgentBench 评估 ===")
    
    adapter = AgentBenchAdapter(
        data_path=DATA_DIR / "agentbench",
        task_type=args.task_type
    )
    
    print(adapter.get_setup_instructions())
    
    results = adapter.evaluate(None)
    print("\n" + adapter.format_results(results))


def run_webarena_evaluation(args):
    """运行WebArena评估"""
    print("\n=== WebArena 评估 ===")
    
    adapter = WebArenaAdapter(
        data_path=DATA_DIR / "webarena",
        use_verified=args.use_verified
    )
    
    print(adapter.get_setup_instructions())
    
    results = adapter.evaluate(None)
    print("\n" + adapter.format_results(results))


def main():
    parser = argparse.ArgumentParser(
        description="Agent Harness评估框架 - 主评估脚本"
    )
    
    parser.add_argument(
        "--benchmark",
        type=str,
        choices=["sample", "swebench", "agentbench", "webarena"],
        default="sample",
        help="选择Benchmark类型"
    )
    
    # SWE-bench参数
    parser.add_argument("--variant", type=str, default="lite",
                       choices=["lite", "verified", "full"],
                       help="SWE-bench变体")
    parser.add_argument("--predictions-path", type=str,
                       help="预测结果文件路径")
    parser.add_argument("--max-workers", type=int, default=4,
                       help="最大并行worker数")
    
    # AgentBench参数
    parser.add_argument("--task-type", type=str, default="os",
                       help="AgentBench任务类型")
    
    # WebArena参数
    parser.add_argument("--use-verified", action="store_true",
                       help="使用WebArena Verified版本")
    
    args = parser.parse_args()
    
    # 根据benchmark类型执行相应评估
    if args.benchmark == "sample":
        run_sample_evaluation(args)
    elif args.benchmark == "swebench":
        run_swebench_evaluation(args)
    elif args.benchmark == "agentbench":
        run_agentbench_evaluation(args)
    elif args.benchmark == "webarena":
        run_webarena_evaluation(args)


if __name__ == "__main__":
    main()
