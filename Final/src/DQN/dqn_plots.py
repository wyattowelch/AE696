"""Plots for satellite DQN training results."""

from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np


def _moving_average(values, window=20):
    """
    Calculate a moving average of episode returns.

    In:
        values (sequence) - episode returns
        window (int) - number of episodes in each average
    Out:
        episodes, average (arrays) - episode indices and their averages
    """
    if window <= 0:
        raise ValueError("window must be greater than zero")

    values = np.asarray(values, dtype=np.float32)
    if len(values) < window:
        return np.array([]), np.array([])

    average = np.convolve(values, np.ones(window) / window, mode="valid")
    episodes = np.arange(window - 1, len(values))
    return episodes, average


def moving_average_plot(episode_returns, loss_history, window=20,
                        output_path=None):
    """
    Save episode returns and optimization loss to an image file.

    In:
        episode_returns (sequence) - total reward for each episode
        loss_history (sequence) - Huber loss for each optimizer update
        window (int) - number of episodes in the moving average
        output_path (str | Path | None) - image path; defaults to results/images
    Out:
        output_path (Path) - location of the saved PNG
    """
    if output_path is None:
        output_path = Path("results") / "images" / "satellite_dqn" / "training.png"
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    ma_episodes, ma_returns = _moving_average(episode_returns, window=window)
    fig, axes = plt.subplots(1, 2, figsize=(12, 4))

    axes[0].plot(episode_returns, color="0.75", linewidth=1, label="Episode return")
    if len(ma_returns):
        axes[0].plot(
            ma_episodes, ma_returns, color="#a6192e", linewidth=2,
            label=f"{window} episode mean",
            )
    axes[0].set_xlabel("Episode")
    axes[0].set_ylabel("Return")
    axes[0].set_title("Satellite control returns")
    axes[0].grid(alpha=0.25)
    axes[0].legend()

    axes[1].plot(loss_history, color="#007a78", linewidth=1)
    axes[1].set_xlabel("Optimization step")
    axes[1].set_ylabel("Huber loss")
    axes[1].set_title("DQN optimization loss")
    axes[1].grid(alpha=0.25)

    fig.tight_layout()
    fig.savefig(output_path, dpi=160)
    plt.close(fig)
    return output_path
