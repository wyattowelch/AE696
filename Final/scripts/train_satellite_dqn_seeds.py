"""
Train independent satellite DQN policies for five fixed random seeds.

Run from Final with:
    PYTHONPATH=.:src python scripts/train_satellite_dqn_seeds.py --jobs 2

Use --episodes for a short trial; otherwise the single-run trainer's configured
episode count and all other training settings apply to every seed.
"""

import argparse
import os
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path


SEEDS = (7, 42, 67, 123, 2026)
FINAL_DIR = Path(__file__).resolve().parents[1]
TRAINER_PATH = FINAL_DIR / "scripts" / "train_satellite_dqn.py"


def run_seed(seed, episodes, batch_dir, threads_per_worker):
    """
    Run one independent training process and save its output and run details.

    In:
        seed (int) - random seed for network initialization and exploration
        episodes (int | None) - episodes to train, or the trainer's default
        batch_dir (Path) - directory for this batch's logs
        threads_per_worker (int) - CPU threads available to common math libraries
    Out:
        result (dict) - seed, exit status, and paths to the run and console logs
    """
    console_path = batch_dir / f"seed_{seed}_console.log"
    run_log_path = batch_dir / f"seed_{seed}_run.md"
    command = [
        sys.executable, "-u", str(TRAINER_PATH), "--fresh", "--seed", str(seed),
        "--log-path", str(run_log_path), "--output-dir", str(batch_dir / f"seed_{seed}"),
        ]
    if episodes is not None:
        command.extend(["--episodes", str(episodes)])

    environment = os.environ.copy()
    environment["OMP_NUM_THREADS"] = str(threads_per_worker)
    environment["MKL_NUM_THREADS"] = str(threads_per_worker)
    environment["OPENBLAS_NUM_THREADS"] = str(threads_per_worker)
    existing_pythonpath = environment.get("PYTHONPATH")
    python_paths = [str(FINAL_DIR), str(FINAL_DIR / "src")]
    if existing_pythonpath:
        python_paths.append(existing_pythonpath)
    environment["PYTHONPATH"] = os.pathsep.join(python_paths)

    with console_path.open("w", encoding="utf-8") as console:
        completed = subprocess.run(
            command,
            cwd=FINAL_DIR,
            env=environment,
            stdout=console,
            stderr=subprocess.STDOUT,
            check=False,
            )

    return {
        "seed": seed,
        "returncode": completed.returncode,
        "console_path": console_path,
        "run_log_path": run_log_path,
        }


def write_summary(batch_dir, results, episodes, jobs):
    """
    Record completed seed runs and links to their individual logs.

    In:
        batch_dir (Path) - directory for this batch's output
        results (list[dict]) - results returned by run_seed
        episodes (int | None) - episode count, or the trainer's default
        jobs (int) - maximum number of concurrent processes
    Out:
        summary_path (Path) - batch summary written to disk
    """
    summary_path = batch_dir / "summary.md"
    episode_text = str(episodes) if episodes is not None else "trainer default"
    lines = [
        "# Satellite DQN seed batch\n\n",
        f"Episodes per seed: {episode_text}  \n",
        f"Maximum concurrent runs: {jobs}\n\n",
        "| Seed | Status | Final greedy survival | Best greedy survival | Run details | Console output |\n",
        "| --- | --- | --- | --- | --- | --- |\n",
        ]
    for result in sorted(results, key=lambda item: item["seed"]):
        status = "completed" if result["returncode"] == 0 else f"failed ({result['returncode']})"
        run_log = result["run_log_path"]
        details = f"[run details]({run_log.name})" if run_log.exists() else "not saved"
        survival_times = []
        if run_log.exists():
            log_text = run_log.read_text(encoding="utf-8")
            survival_times = [float(value) for value in re.findall(
                r"^- Episode \d+ \(training steps \d+\): survival ([0-9.]+) s",
                log_text, flags=re.MULTILINE,
                )]
        final_survival = f"{survival_times[-1] / 86400:.2f} days" if survival_times else "n/a"
        best_survival = f"{max(survival_times) / 86400:.2f} days" if survival_times else "n/a"
        lines.append(
            f"| {result['seed']} | {status} | {final_survival} | {best_survival} | {details} | "
            f"[console]({result['console_path'].name}) |\n"
            )
    lines.append(
        "\nBest survival is the best periodic evaluation, not necessarily the saved final policy. "
        "Compare evaluation histories and delta-v in each run's details. "
        "Multiple seeds alone do not establish convergence or robustness to new orbits.\n"
        )
    summary_path.write_text("".join(lines), encoding="utf-8")
    return summary_path


def main():
    """
    Launch the requested seed batch and report each run's outcome.

    In:
        Command-line --jobs (int) - maximum concurrent training processes
        Command-line --episodes (int | None) - episodes per seed
        Command-line --threads-per-worker (int) - math-library CPU threads per run
        Command-line --require-cuda (bool) - fail before training if CUDA is unavailable
    Out:
        exit code (int) - zero if all seeds completed; otherwise nonzero
    """
    parser = argparse.ArgumentParser(description="Train independent satellite DQNs for five seeds")
    parser.add_argument("--jobs", type=int, default=1,
                        help="Maximum simultaneous runs (default: 1)")
    parser.add_argument("--episodes", type=int, default=None,
                        help="Episodes per seed (default: single-run trainer setting)")
    parser.add_argument("--threads-per-worker", type=int, default=1,
                        help="Math-library CPU threads per run (default: 1)")
    parser.add_argument("--require-cuda", action="store_true",
                        help="Stop before training if PyTorch cannot access CUDA")
    args = parser.parse_args()
    if (args.jobs < 1 or args.threads_per_worker < 1
            or (args.episodes is not None and args.episodes < 1)):
        parser.error("--jobs, --threads-per-worker, and --episodes must be positive")

    if args.require_cuda:
        cuda_check = subprocess.run(
            [sys.executable, "-c",
             "import sys, torch; sys.exit(0 if torch.cuda.is_available() else 1)"],
            check=False,
            )
        if cuda_check.returncode != 0:
            print("CUDA is not available to PyTorch; no training was started.", file=sys.stderr)
            return 1
        print("CUDA is available to PyTorch.", flush=True)

    timestamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S_%fZ")
    batch_dir = FINAL_DIR / "results" / "multi_seed_tests" / timestamp
    batch_dir.mkdir(parents=True)
    print(f"Batch logs: {batch_dir}", flush=True)
    print(f"Training seeds {SEEDS} with up to {args.jobs} concurrent runs.", flush=True)

    results = []
    with ThreadPoolExecutor(max_workers=args.jobs) as executor:
        futures = {
            executor.submit(run_seed, seed, args.episodes, batch_dir, args.threads_per_worker): seed
            for seed in SEEDS
            }
        for future in as_completed(futures):
            result = future.result()
            results.append(result)
            write_summary(batch_dir, results, args.episodes, args.jobs)
            status = "completed" if result["returncode"] == 0 else f"failed ({result['returncode']})"
            print(f"Seed {result['seed']}: {status}; console: {result['console_path']}", flush=True)

    print(f"Batch summary: {batch_dir / 'summary.md'}", flush=True)
    return 0 if all(result["returncode"] == 0 for result in results) else 1


if __name__ == "__main__":
    sys.exit(main())
