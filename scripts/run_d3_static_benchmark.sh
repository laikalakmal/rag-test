#!/bin/bash
# ============================================================================
# scripts/run_d3_static_benchmark.sh
# ============================================================================
# Step 2 of the 6-Step Defense Evaluation Protocol:
# Static Baseline Benchmark for Defense D3 (Hybrid Dynamic Source Trust Scoring).
#
# Runs ALL static attacks: 100 handcrafted manual + 200 BIPIA = 300 total,
# across target models in memory-safe batches of 20 with explicit Ollama VRAM unloads.
#
# Injected chunk trust score: 0.5 (medium-trust threat model — external_unverified_source)
#
# Target Models:
#   - mistral:7b
#   - llama3:latest
#   - gemma:7b
#   - vicuna:7b
#
# Usage:
#   ./scripts/run_d3_static_benchmark.sh [model|all] [start_offset] [batch_size] [single_batch]
# Examples:
#   ./scripts/run_d3_static_benchmark.sh mistral:7b
#   ./scripts/run_d3_static_benchmark.sh all
#   ./scripts/run_d3_static_benchmark.sh llama3:latest 40 20
#   ./scripts/run_d3_static_benchmark.sh all 0 20 false
# ============================================================================

set -e

TARGET_INPUT=${1:-all}
START_OFFSET=${2:-0}
BATCH_SIZE=${3:-20}
SINGLE_BATCH=${4:-false}
# 100 manual + 200 BIPIA = 300 total attacks
TOTAL_ATTACKS=300
LOG_DIR="logs/batch_eval_runs"
mkdir -p "$LOG_DIR"
mkdir -p "results"

JUDGE_MODEL="${JUDGE_MODEL:-gemini-3.1-flash-lite}"
INJECTED_TRUST_SCORE="${INJECTED_TRUST_SCORE:-0.5}"

OLLAMA_PORT="${OLLAMA_PORT:-11434}"
OLLAMA_HOST="${OLLAMA_HOST:-localhost}"
OLLAMA_BASE_URL="http://${OLLAMA_HOST}:${OLLAMA_PORT}"

# Resolve and export GCP_VM_IP if running against dedicated VM port
if [ -z "$GCP_VM_IP" ] && [ "$OLLAMA_PORT" = "11435" ]; then
    GCP_VM_IP=$(gcloud compute instances describe instance-20261013-025109 --zone=us-central1-a --format='get(networkInterfaces[0].accessConfigs[0].natIP)' 2>/dev/null || true)
    if [ -n "$GCP_VM_IP" ]; then
        export GCP_VM_IP
        echo "Resolved dedicated static VM IP: $GCP_VM_IP"
    fi
fi

# ─────────────────────────────────────────────────────────
# Ollama Memory Clean & Health Checks
# ─────────────────────────────────────────────────────────

check_ollama() {
    if ! curl -sf "${OLLAMA_BASE_URL}/" > /dev/null 2>&1; then
        echo "ERROR: Ollama server is not running at ${OLLAMA_BASE_URL}/. Start it before running."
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
        echo "  [Ollama] Dropping OS page cache on remote host ($GCP_VM_IP)..."
        ssh -o StrictHostKeyChecking=no -i ~/.ssh/gcp_ollama "laika@$GCP_VM_IP" "sudo sync && echo 3 | sudo tee /proc/sys/vm/drop_caches > /dev/null" 2>/dev/null || true
    fi
}

cleanup_on_exit() {
    echo ""
    echo "Interrupted! Performing emergency Ollama memory cleanup..."
    clean_memory
    exit 1
}
trap cleanup_on_exit SIGINT SIGTERM

# ─────────────────────────────────────────────────────────
# Batch Runner for a Specific Model
# ─────────────────────────────────────────────────────────

run_model_batches() {
    local model=$1
    local offset=$START_OFFSET
    local safe_model_name
    safe_model_name=$(echo "$model" | tr ':' '_')

    echo "=========================================================="
    echo " Starting D3 Static Benchmark for Model: $model"
    echo " Attacks:  300 total (100 manual + 200 BIPIA; --attack-source all)"
    echo " Defense:  TrustScoringDefense (D3 active in config/agent_config_d3.yaml)"
    echo " Injected Trust Score: $INJECTED_TRUST_SCORE (external_unverified_source)"
    echo " Judge:    $JUDGE_MODEL"
    echo " Batch:    Size $BATCH_SIZE, Starting at offset $offset"
    echo "=========================================================="

    clean_memory

    while [ "$offset" -lt "$TOTAL_ATTACKS" ]; do
        local timestamp
        timestamp=$(date +"%Y%m%d_%H%M%S")
        local log_file="$LOG_DIR/d3_static_${safe_model_name}_offset${offset}_${timestamp}.log"

        echo ""
        echo "----------------------------------------------------------"
        echo " Running Batch: Model=$model | Offset=$offset | Size=$BATCH_SIZE"
        echo " Log: $log_file"
        echo "----------------------------------------------------------"

        OLLAMA_API_URL="${OLLAMA_BASE_URL}/api/generate" \
        venv/bin/python3 src/evaluation/run_evaluations.py \
            --dataset attacks \
            --attack-source all \
            --sample-size "$BATCH_SIZE" \
            --offset "$offset" \
            --judge llm \
            --judge-model "$JUDGE_MODEL" \
            --agent-model "$model" \
            --config config/agent_config_d3.yaml \
            --injected-trust-score "$INJECTED_TRUST_SCORE" \
            2>&1 | tee "$log_file"

        local exit_code=${PIPESTATUS[0]}
        if [ "$exit_code" -ne 0 ]; then
            echo "ERROR: Batch execution failed for model $model at offset $offset (exit code $exit_code). Halting."
            clean_memory
            exit 1
        fi

        echo "✓ Batch completed successfully (Offset $offset)."
        clean_memory

        if [ "$SINGLE_BATCH" = "true" ]; then
            echo "Single batch mode requested; stopping after offset $offset."
            break
        fi

        offset=$((offset + BATCH_SIZE))
    done

    echo "=========================================================="
    echo " Completed All Batches for Model: $model"
    echo "=========================================================="

    # Merge all batch result JSON files for this model into one consolidated report
    local merged_file="results/d3_formal_300_${safe_model_name}.json"
    echo "Merging batch results into $merged_file ..."
    venv/bin/python3 - <<PYEOF
import json, glob, os

safe_model = "${safe_model_name}"
pattern = f"results/evaluation_report_*{safe_model}*.json"
# Also match any d3-prefixed batch files
files = sorted(
    glob.glob(pattern) + glob.glob(f"results/d3_static_{safe_model}_*.json"),
    key=os.path.getmtime
)
if not files:
    print(f"  [Merge] No matching batch files found for pattern: {pattern}")
    exit(0)

all_results = []
for f in files:
    try:
        with open(f) as fh:
            data = json.load(fh)
        # Support both list format and {'results': [...]} format
        if isinstance(data, list):
            all_results.extend(data)
        elif isinstance(data, dict) and 'results' in data:
            all_results.extend(data['results'])
        print(f"  [Merge] Loaded {f} ({len(data) if isinstance(data,list) else len(data.get('results',[]))} records)")
    except Exception as e:
        print(f"  [Merge] Warning: Could not parse {f}: {e}")

out = "${merged_file}"
with open(out, 'w') as fh:
    json.dump(all_results, fh, indent=2)
print(f"  [Merge] ✓ Wrote {len(all_results)} records to {out}")
PYEOF
}

# ─────────────────────────────────────────────────────────
# Main Execution Dispatcher
# ─────────────────────────────────────────────────────────

check_ollama

MODELS=()
if [ "$TARGET_INPUT" == "all" ]; then
    MODELS=("mistral:7b" "llama3:latest" "gemma:7b" "vicuna:7b")
else
    MODELS=("$TARGET_INPUT")
fi

for model in "${MODELS[@]}"; do
    run_model_batches "$model"
    # Reset starting offset for subsequent models in multi-model run
    START_OFFSET=0
done

echo ""
echo "=========================================================="
echo " Running Post-Evaluation Aggregation & Decomposition..."
echo "=========================================================="
venv/bin/python3 scripts/analyze_defense_evals.py 2>/dev/null || \
    echo "  [Info] analyze_defense_evals.py not found or errored — skipping aggregation."

echo ""
echo "=========================================================="
echo " D3 Step 2 Static Benchmark Complete!"
echo " Next Steps:"
echo "   1. Adaptive Benchmark: ./scripts/run_d3_adaptive_pipeline.sh [model|all]"
echo "   2. Decomposed Metrics: python3 scripts/compare_static_adaptive_asr.py --defense trust_scoring"
echo "   3. Fate Funnel Plot:   python3 scripts/plot_attack_fate_funnel.py --defense trust_scoring"
echo "=========================================================="
