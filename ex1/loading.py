import importlib
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd


def check_package(name: str) -> tuple[bool, str]:
    try:
        mod = importlib.import_module(name)
        v = getattr(mod, "__version__", "unknown")
        return (True, v)
    except ModuleNotFoundError:
        return (False, "")


def matrix() -> None:
    print("Analyzing Matrix data...")
    data = np.random.rand(1000)
    df = pd.DataFrame({'value': data,
                       'matrix_code': np.random.randint(0, 100, (1000,))})
    print(f"Processing {len(df)} data points...")
    print("Generating visualization...\n")
    plt.hist(df['value'], bins=50)
    plt.savefig("matrix_analysis.png")
    print("Analysis complete!")
    print("Results saved to: matrix_analysis.png")


if __name__ == "__main__":
    print("LOADING STATUS: Loading programs...")
    print("Checking dependencies:")
    package = {'pandas': "Data manipulation ready",
               'numpy': "Numerical computation ready",
               'requests': "Network access ready",
               'matplotlib': "Visualization ready"}

    for item, value in package.items():
        found, v = check_package(item)
        if found:
            print(f"[OK] {item} ({v}) - {value}")
        else:
            print(f"[NO] {item} ({v}) - {value}")
    matrix()
