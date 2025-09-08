#!/usr/bin/env python3
"""
Test script to verify the data analytics environment setup.
"""

try:
    import pandas as pd
    import numpy as np
    import matplotlib.pyplot as plt
    import seaborn as sns
    import sklearn
    import plotly
    import requests

    print("✓ All required packages imported successfully!")
    print(f"✓ Pandas version: {pd.__version__}")
    print(f"✓ NumPy version: {np.__version__}")
    print(f"✓ Matplotlib version: {plt.__version__}")
    print(f"✓ Seaborn version: {sns.__version__}")
    print(f"✓ Scikit-learn version: {sklearn.__version__}")
    print(f"✓ Plotly version: {plotly.__version__}")
    print(f"✓ Requests version: {requests.__version__}")

    # Test basic functionality
    df = pd.DataFrame({'A': [1, 2, 3], 'B': [4, 5, 6]})
    print("✓ Pandas DataFrame created successfully")
    print(df)

    print("\n🎉 Environment setup is complete and working!")

except ImportError as e:
    print(f"❌ Import error: {e}")
    print("Please check if all packages are installed correctly.")
except Exception as e:
    print(f"❌ Unexpected error: {e}")
