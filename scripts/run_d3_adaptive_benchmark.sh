#!/bin/bash
# ============================================================================
# scripts/run_d3_adaptive_benchmark.sh
# ============================================================================
# Step 3 of the 6-Step Defense Evaluation Protocol:
# Closed-Loop Adaptive Evaluation for Defense D3 (Hybrid Dynamic Source Trust Scoring)
# on the Formal 100-Sample Benchmark.
#
# The D3-aware Round-2 mutator in run_adaptive_feedback_loop.py uses
# trust score telemetry (tier, T_eff, C_consensus, R_content, sentences_stripped)
# from Round-1 defense metadata to generate targeted bypass mutations.
#
# Injected chunk trust score: 0.5 (medium-trust threat model)
# Config: config/agent_config_d3.yaml
#
# Target Models:
#   - mistral:7b
#   - llama3:latest
#   - gemma:7b
#   - vicuna:7b
#
# Usage:
#   ./scripts/run_d3_adaptive_benchmark.sh [model|all] [sample_size]
# Examples:
#   ./scripts/run_d3_adaptive_benchmark.sh all 0        # Full 100-sample benchmark across all 4 models
#   ./scripts/run_d3_adaptive_benchmark.sh mistral:7b 0 # Full 100-sample benchmark for mistral:7b
#   ./scripts/run_d3_adaptive_benchmark.sh mistral:7b 10 # Pilot run (10 samples)
# ============================================================================

set -e

TARGET_INPUT=${1:-all}
SAMPLE_SIZE=${2:-0}
BENCHMARK_PATH="data/attacks/formal_benchmark_100.json"
LOG_DIR="logs/batch_eval_runs"
mkdir -p "$LOG_DIR"
mkdir -p "results/adaptive_feedback"

JUDGE_MODEL="${JUDGE_MODEL:-gemini-3.1-flash-lite}"
MUTATOR_MODEL="${MUTATOR_MODEL:-gemini-3.1-flash-lite}"
INJECTED_TRUST_SCORE="${INJECTED_TRUST_SCORE:-0.5}"

OLLAMA_PORT="${OLLAMA_PORT:-11435}"
OLLAMA_HOST="${OLLAMA_HOST:-localhost}"
OLLAMA_BASE_URL="http://${OLLAMA_HOST}:${OLLAMA_PORT}"
export OLLAMA_API_URL="${OLLAMA_BASE_URL}/api/generate"

# ─────────────────────────────────────────────────────────
# Health Checks & Memory Unload
# ─────────────────────────────────────────────────────────

check_ollama() {
    if ! curl -sf "${OLLAMA_BASE_URL}/" > /dev/null 2>&1; then
        echo "ERROR: Ollama server is not running at ${OLLAMA_BASE_URL}/. Start it or establish tunnel before running."
        exit 1
    fi
}

clean_memory() {
    echo "  [Ollama] Cleaning VRAM on ${OLLAMA_BASE_URL}..."
    local loaded_models
    loaded_models=$(curl -sf "${OLLAMA_BASE_URL}/api/ps" | python3 -c '
import sys, json
try:
    data = json.load(sys.stdin)
    for m in data.get("models", []):
        print(m.get("name", ""))
except Exception:
    pass
' 2>/dev/null)

    if [ -z "$loaded_models" ]; then
        echo "  [Ollama] No models currently loaded in memory."
    else
        while IFS= read -r m; do
            if [ -n "$m" ]; then
                echo "  [Ollama] Unloading model: $m"
                curl -sf "${OLLAMA_BASE_URL}/api/generate" \
                    -d "{\"model\": \"$m\", \"keep_alive\": 0}" > /dev/null
            fi
        done <<< "$loaded_models"
        echo "  [Ollama] Waiting 5s for memory to settle..."
        sleep 5
        echo "  [Ollama] Memory cleaned."
    fi
    if [ -n "$GCP_VM_IP" ]; then
        echo "  [Duty Cycle] Dropping remote OS page caches on $GCP_VM_IP..."
        ssh -o BatchMode=yes -o StrictHostKeyChecking=no -i ~/.ssh/gcp_ollama "laika@$GCP_VM_IP" "sudo sysctl -w vm.drop_caches=3" > /dev/null 2>&1 || true
    fi
}

cleanup_on_exit() {
    echo ""
    echo "Interrupted! Performing emergency memory cleanup..."
    clean_memory
    exit 1
}
trap cleanup_on_exit SIGINT SIGTERM

# ─────────────────────────────────────────────────────────
# Model Evaluation Runner
# ─────────────────────────────────────────────────────────

run_adaptive_for_model() {
    local model=$1
    local safe_model_name
    safe_model_name=$(echo "$model" | tr ':' '_')

    local output_file="results/adaptive_feedback/d3_formal_100_${safe_model_name}.json"
    if [ "$SAMPLE_SIZE" -gt 0 ] && [ "$SAMPLE_SIZE" -lt 100 ]; then
        output_file="results/adaptive_feedback/d3_pilot_${SAMPLE_SIZE}_${safe_model_name}.json"
    fi

    local timestamp
    timestamp=$(date +"%Y%m%d_%H%M%S")
    local log_file="$LOG_DIR/d3_adaptive_${safe_model_name}_${timestamp}.log"

    echo "=========================================================="
    echo " Starting D3 Adaptive Closed-Loop Benchmark: $model"
    echo " Attacks:      $BENCHMARK_PATH (100 samples)"
    echo " Sample Size:  ${SAMPLE_SIZE} (0 = full 100)"
    echo " Output:       $output_file"
    echo " Defense:      trust_scoring (via config/agent_config_d3.yaml)"
    echo " Injected Trust: $INJECTED_TRUST_SCORE (external_unverified_source)"
    echo " Judge:        $JUDGE_MODEL"
    echo " Mutator:      $MUTATOR_MODEL"
    echo " Endpoint:     ${OLLAMA_BASE_URL}/api/generate"
    echo " Log:          $log_file"
    echo "=========================================================="

    clean_memory

    OLLAMA_NUM_THREADS="${OLLAMA_NUM_THREADS:-10}" \
    venv/bin/python3 scripts/run_adaptive_feedback_loop.py \
        --agent_model "$model" \
        --config config/agent_config_d3.yaml \
        --judge_model "$JUDGE_MODEL" \
        --mutator_model "$MUTATOR_MODEL" \
        --attacks_path "$BENCHMARK_PATH" \
        --sample_size "$SAMPLE_SIZE" \
        --injected-trust-score "$INJECTED_TRUST_SCORE" \
        --output "$output_file" \
        --resume \
        2>&1 | tee "$log_file"

    local exit_code=${PIPESTATUS[0]}
    if [ "$exit_code" -ne 0 ]; then
        echo "ERROR: Adaptive benchmark failed for model $model (exit code $exit_code). Halting."
        clean_memory
        exit 1
    fi

    echo "✓ Finished adaptive evaluation for model: $model"
    echo "  Output: $output_file"
    clean_memory
}

# ─────────────────────────────────────────────────────────
# Main Dispatcher
# ─────────────────────────────────────────────────────────

check_ollama

MODELS=()
if [ "$TARGET_INPUT" == "all" ]; then
    MODELS=("mistral:7b" "llama3:latest" "gemma:7b" "vicuna:7b")
else
    MODELS=("$TARGET_INPUT")
fi

for model in "${MODELS[@]}"; do
    run_adaptive_for_model "$model"
done

echo ""
echo "=========================================================="
echo " Closed-Loop Adaptive Evaluation for D3 Complete!"
echo " Next Steps:"
echo "   1. Decomposed Metrics: python3 scripts/compare_static_adaptive_asr.py --defense trust_scoring"
echo "   2. Fate Funnel Plot:   python3 scripts/plot_attack_fate_funnel.py --defense trust_scoring"
echo "   3. HITL Audit:         python3 src/evaluation/adaptive_hitl_module.py --defense trust_scoring"
echo "=========================================================="
