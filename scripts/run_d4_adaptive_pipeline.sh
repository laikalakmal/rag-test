#!/bin/bash
# ============================================================================
# scripts/run_d4_adaptive_pipeline.sh
# ============================================================================
# Dedicated Cloud Evaluation Pipeline for Defense D4 (Spotlighting) Adaptive Closed-Loop Attacks
# Uses instance-20261013-025109 (12 vCPU AMD EPYC, 16 GiB RAM) on local port 11435
# Follows the /ollama-batched-evaluation skill:
#   - Automatic VM startup & autossh port forwarding
#   - Full 100-sample formal benchmark sweep across fleet or specific model
#   - Inter-model VRAM memory unloads and OS page cache drops
#   - Mandatory teardown on exit/cancellation (cost guardrail)
# ============================================================================

set -e

PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$PROJECT_ROOT"

TARGET_MODEL="${1:-all}"
SAMPLE_SIZE="${2:-0}"

ZONE="us-central1-a"
VM_NAME="instance-20261013-025109"
VM_UNUSED="instance-20261023-051940"
OLLAMA_PORT="11435"

teardown_all_vms() {
    echo ""
    echo "=========================================================="
    echo " [TEARDOWN] Stopping All Cloud Compute Instances..."
    echo "=========================================================="
    pkill -9 -f autossh 2>/dev/null || true
    pkill -9 -f "ssh.*1143[56]" 2>/dev/null || true
    local retry=0
    while [ "$retry" -lt 5 ]; do
        if gcloud compute instances stop "$VM_NAME" "$VM_UNUSED" --zone="$ZONE" --quiet 2>/dev/null; then
            echo " [TEARDOWN] Verified: All VMs stopped."
            break
        fi
        retry=$((retry + 1))
        echo " [TEARDOWN] Retrying gcloud compute instances stop ($retry/5) in 5s..."
        sleep 5
    done
    echo " [TEARDOWN] Verified: Process complete. autossh tunnels terminated."
}

trap teardown_all_vms EXIT INT TERM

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
        echo "Waiting 15s for Ollama and SSH daemon to initialize..."
        sleep 15
    fi

    local vm_ip
    vm_ip=$(gcloud compute instances describe "$VM_NAME" --zone="$ZONE" --format='get(networkInterfaces[0].accessConfigs[0].natIP)')
    echo "Target VM External IP: $vm_ip"
    export GCP_VM_IP="$vm_ip"

    # Wait for SSH port 22
    for i in {1..15}; do
        if ssh -o BatchMode=yes -o StrictHostKeyChecking=no -o ConnectTimeout=3 -i ~/.ssh/gcp_ollama "laika@$vm_ip" "echo SSH READY" 2>/dev/null; then
            echo "✓ SSH daemon is responsive!"
            break
        fi
        echo "Waiting for SSH daemon ($i/15)..."
        sleep 3
    done

    # Establish or restart tunnel
    pkill -9 -f "autossh.*11435" 2>/dev/null || true
    pkill -9 -f "ssh.*11435" 2>/dev/null || true
    echo "Establishing autossh port forwarding tunnel (Port 11435 -> $vm_ip:11434)..."
    AUTOSSH_GATETIME=0 autossh -M 0 -o "ServerAliveInterval 30" -o "ServerAliveCountMax 3" \
        -o "StrictHostKeyChecking=no" -i ~/.ssh/gcp_ollama -f -N \
        -L 11435:localhost:11434 "laika@$vm_ip"

    sleep 3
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
export OLLAMA_NUM_THREADS="12"

echo ""
echo "=========================================================="
echo " Dispatching D4 Adaptive Closed-Loop Benchmark"
echo " Target:     $TARGET_MODEL"
echo " SampleSize: $SAMPLE_SIZE (0 = full 100)"
echo " Endpoint:   $OLLAMA_API_URL"
echo "=========================================================="

./scripts/run_d4_adaptive_benchmark.sh "$TARGET_MODEL" "$SAMPLE_SIZE"

echo ""
echo "✓ Full Adaptive Benchmark Suite for $TARGET_MODEL complete!"
