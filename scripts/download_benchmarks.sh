#!/bin/bash
# Benchmark下载脚本

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(dirname "$SCRIPT_DIR")"
DATA_DIR="$PROJECT_ROOT/data"

echo "=== Agent Harness Evaluation - Benchmark下载工具 ==="
echo "数据目录: $DATA_DIR"
echo ""

# 创建数据目录
mkdir -p "$DATA_DIR"

download_swebench_lite() {
    echo "下载 SWE-bench Lite..."
    
    SWEBENCH_DIR="$DATA_DIR/swebench"
    mkdir -p "$SWEBENCH_DIR"
    
    # 克隆仓库
    if [ ! -d "$SWEBENCH_DIR/SWE-bench" ]; then
        echo "克隆 SWE-bench 仓库..."
        git clone https://github.com/princeton-nlp/SWE-bench.git "$SWEBENCH_DIR/SWE-bench"
    else
        echo "SWE-bench 仓库已存在，跳过克隆"
    fi
    
    # 安装依赖
    echo "安装 SWE-bench..."
    pip install -e "$SWEBENCH_DIR/SWE-bench"
    
    echo "✓ SWE-bench Lite 下载完成"
    echo "注意: 运行评估需要Docker环境和至少120GB磁盘空间"
}

download_agentbench_sample() {
    echo "下载 AgentBench 示例数据..."
    
    AGENTBENCH_DIR="$DATA_DIR/agentbench"
    mkdir -p "$AGENTBENCH_DIR"
    
    # 克隆仓库
    if [ ! -d "$AGENTBENCH_DIR/AgentBench" ]; then
        echo "克隆 AgentBench 仓库..."
        git clone https://github.com/THUDM/AgentBench.git "$AGENTBENCH_DIR/AgentBench"
    else
        echo "AgentBench 仓库已存在，跳过克隆"
    fi
    
    # 安装依赖
    echo "安装 AgentBench 依赖..."
    cd "$AGENTBENCH_DIR/AgentBench"
    pip install -r requirements.txt
    cd "$PROJECT_ROOT"
    
    echo "✓ AgentBench 示例数据下载完成"
    echo "注意: 运行完整评估需要Docker Compose环境"
}

download_webarena() {
    echo "下载 WebArena..."
    
    WEBARENA_DIR="$DATA_DIR/webarena"
    mkdir -p "$WEBARENA_DIR"
    
    # 安装WebArena Verified (推荐)
    echo "安装 WebArena Verified..."
    pip install webarena-verified
    
    # 克隆仓库获取配置文件
    if [ ! -d "$WEBARENA_DIR/webarena" ]; then
        echo "克隆 WebArena 仓库..."
        git clone https://github.com/web-arena-x/webarena.git "$WEBARENA_DIR/webarena"
    else
        echo "WebArena 仓库已存在，跳过克隆"
    fi
    
    echo "✓ WebArena 下载完成"
    echo "注意: 需要配置网站环境变量或使用Docker镜像"
}

download_all() {
    echo "下载所有Benchmark..."
    download_swebench_lite
    echo ""
    download_agentbench_sample
    echo ""
    download_webarena
    echo ""
    echo "✓ 所有Benchmark下载完成"
}

# 主逻辑
case "${1:-help}" in
    swebench-lite)
        download_swebench_lite
        ;;
    agentbench-sample)
        download_agentbench_sample
        ;;
    webarena)
        download_webarena
        ;;
    all)
        download_all
        ;;
    help|*)
        echo "用法: $0 {swebench-lite|agentbench-sample|webarena|all}"
        echo ""
        echo "选项:"
        echo "  swebench-lite       下载 SWE-bench Lite (轻量级版本)"
        echo "  agentbench-sample   下载 AgentBench 示例数据"
        echo "  webarena            下载 WebArena"
        echo "  all                 下载所有Benchmark"
        echo ""
        echo "示例:"
        echo "  $0 swebench-lite"
        echo "  $0 all"
        exit 1
        ;;
esac
