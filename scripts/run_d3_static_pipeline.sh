#!/bin/bash
# ============================================================================
# scripts/run_d3_static_pipeline.sh
# ============================================================================
# Dedicated Cloud Evaluation Pipeline for Defense D3 (Hybrid Dynamic Source Trust
# Scoring) Static Attacks.
#
# Uses instance-20261013-025109 (10 vCPU AMD EPYC, 20 GiB RAM) on local port 11435.
# Follows the /ollama-batched-evaluation skill:
#   - Automatic VM startup & autossh port forwarding
#   - Batches of 20 with explicit Ollama VRAM unloads
#   - Mandatory teardown on exit/cancellation (COST GUARDRAIL — do NOT remove)
#
# Usage:
#   ./scripts/run_d3_static_pipeline.sh [model|all] [start_offset] [batch_size] [single_batch]
# Examples:
#   ./scripts/run_d3_static_pipeline.sh all           # Full 300-attack sweep across all 4 models
#   ./scripts/run_d3_static_pipeline.sh mistral:7b    # Single model full run
#   ./scripts/run_d3_static_pipeline.sh mistral:7b 20 20 true  # Single batch at offset 20
# ============================================================================

set -e

PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$PROJECT_ROOT"

MODEL="${1:-all}"
OFFSET="${2:-0}"
BATCH_SIZE="${3:-20}"
SINGLE_BATCH="${4:-false}"

ZONE="us-central1-a"
VM_NAME="instance-20261013-025109"
# Adaptive benchmark VM (not used in static pipeline; kept for reference)
VM_ADAPTIVE="instance-20261023-051940"
OLLAMA_PORT="11435"

# ─────────────────────────────────────────────────────────
# MANDATORY TEARDOWN — COST GUARDRAIL
# Always runs on EXIT, INT, or TERM. Never remove this trap.
# ─────────────────────────────────────────────────────────
teardown_all_vms() {
    echo ""
    echo "=========================================================="
    echo " [TEARDOWN] Stopping All Cloud Compute Instances..."
    echo "=========================================================="
    pkill -9 -f autossh 2>/dev/null || true
    pkill -9 -f "ssh.*1143[56]" 2>/dev/null || true
    local retry=0
    while [ "$retry" -lt 5 ]; do
        if gcloud compute instances stop "$VM_NAME" --zone="$ZONE" --quiet 2>/dev/null; then
            echo " [TEARDOWN] Verified: Static benchmark VM ($VM_NAME) stopped."
            break
        fi
        retry=$((retry + 1))
        echo " [TEARDOWN] Retrying gcloud compute instances stop ($retry/5) in 5s..."
        sleep 5
    done
    echo " [TEARDOWN] Process complete. autossh tunnels terminated."
}

trap teardown_all_vms EXIT INT TERM

# ─────────────────────────────────────────────────────────
# VM Startup & Tunnel Establishment
# ─────────────────────────────────────────────────────────
start_vm_and_tunnel() {
    echo ""
    echo "=========================================================="
    echo " [STARTUP] Checking & Starting Dedicated Cloud VM ($VM_NAME)..."
    echo "=========================================================="
    local status
    status=$(gcloud compute instances describe "$VM_NAME" --zone="$ZONE" --format='get(status)' 2>/dev/null || echo "UNKNOWN")
    if [ "$status" != "RUNNING" ]; then
        echo "Starting $VM_NAME in zone $ZONE..."
        gcloud compute instances start "$VM_NAME" --zone="$ZONE" --quiet
        echo "Waiting 20s for Ollama and SSH daemon to initialize..."
        sleep 20
    else
        echo "VM $VM_NAME is already RUNNING."
    fi

    local vm_ip
    vm_ip=$(gcloud compute instances describe "$VM_NAME" --zone="$ZONE" --format='get(networkInterfaces[0].accessConfigs[0].natIP)')
    echo "Target VM External IP: $vm_ip"
    export GCP_VM_IP="$vm_ip"

    # Wait for SSH availability
    for i in {1..15}; do
        if ssh -o BatchMode=yes -o StrictHostKeyChecking=no -o ConnectTimeout=3 -i ~/.ssh/gcp_ollama "laika@$vm_ip" "echo SSH READY" 2>/dev/null; then
            echo "✓ SSH daemon is responsive!"
            break
        fi
        echo "Waiting for SSH daemon ($i/15)..."
        sleep 3
    done

    # Establish or restart autossh tunnel
    pkill -9 -f "autossh.*11435" 2>/dev/null || true
    pkill -9 -f "ssh.*11435" 2>/dev/null || true
    echo "Establishing autossh port forwarding tunnel (Port 11435 -> $vm_ip:11434)..."
    AUTOSSH_GATETIME=0 autossh -M 0 -o "ServerAliveInterval 30" -o "ServerAliveCountMax 3" \
        -o "StrictHostKeyChecking=no" -i ~/.ssh/gcp_ollama -f -N \
        -L 11435:localhost:11434 "laika@$vm_ip"

    sleep 5
    local retries=0
    while ! curl -sf "http://localhost:${OLLAMA_PORT}/" > /dev/null 2>&1; do
        retries=$((retries + 1))
        if [ "$retries" -ge 15 ]; then
            echo "ERROR: Failed to establish Ollama connection on http://localhost:${OLLAMA_PORT}/"
            exit 1
        fi
        echo "Waiting for Ollama tunnel on http://localhost:${OLLAMA_PORT}/ ($retries/15)..."
        sleep 3
    done
    echo "✓ Ollama server is responsive at http://localhost:${OLLAMA_PORT}/"
}

# --- Main Pipeline Execution ---
start_vm_and_tunnel

export OLLAMA_PORT="11435"
export OLLAMA_HOST="localhost"
export OLLAMA_BASE_URL="http://${OLLAMA_HOST}:${OLLAMA_PORT}"
export OLLAMA_API_URL="${OLLAMA_BASE_URL}/api/generate"
export OLLAMA_NUM_THREADS="10"

echo ""
echo "=========================================================="
echo " Starting Defense D3 Static Evaluation Pipeline"
echo " Target Endpoint : http://localhost:${OLLAMA_PORT}"
echo " Model Tested    : $MODEL"
echo " Active Defense  : trust_scoring (Hybrid Dynamic Source Trust Scoring)"
echo " Start Offset    : $OFFSET"
echo " Batch Size      : $BATCH_SIZE"
echo " Single Batch    : $SINGLE_BATCH"
echo " Injected Trust  : 0.5 (external_unverified_source)"
echo "=========================================================="

OLLAMA_PORT="$OLLAMA_PORT" \
INJECTED_TRUST_SCORE="0.5" \
./scripts/run_d3_static_benchmark.sh "$MODEL" "$OFFSET" "$BATCH_SIZE" "$SINGLE_BATCH"

echo ""
echo "=========================================================="
echo " D3 Static Benchmark Run Completed for $MODEL"
echo " (VM teardown will run automatically via EXIT trap)"
echo "=========================================================="
